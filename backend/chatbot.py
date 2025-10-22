import json
import time
import re
from typing import Dict, List
from ollama import Client  # pip install ollama
from intent_classifier import classify_intent

class AdvancedLLMChatbot:
    def __init__(self, model: str = "llama3.2:3b", policy_file: str = "policy.txt", log_file: str = "data/logs.json"):
        self.client = Client()  # Ollama LLM (no model argument)
        self.model = model      # Store model name for later use
        self.policy_file = policy_file
        self.log_file = log_file
        self.load_policies()
        self.initialize_logs()
        self.conversation_history: List[Dict[str, str]] = []  # Multi-turn context

    # ---------------------- Seat Availability Logic ---------------------- #
    def get_available_seats(self, flight_number: str = None, seat_class: str = "first") -> list:
        """
        Returns a list of available seats for the given flight and class by checking booking.json.
        For demo, only first class seats are handled and hardcoded; extend as needed.
        """
        # Define all first class seats (demo)
        all_seats = ["12A", "12B", "14C", "15D", "18F"]
        try:
            with open("data/booking.json", "r") as f:
                bookings = json.load(f)
        except Exception:
            bookings = {}
        booked_seats = [b.get("seat") for b in bookings.values() if b.get("seat") in all_seats]
        available_seats = [s for s in all_seats if s not in booked_seats]
        return available_seats

    def get_seat_availability_from_api(self, flight_number: str) -> list:
        """
        Fetches seat availability for a given flight number using an external API.
        """
        try:
            # Replace with actual API call logic
            # Example: Mock API response
            api_response = {
                "flight_number": flight_number,
                "available_seats": ["12A", "12B", "14C", "15D", "18F"]
            }
            return api_response.get("available_seats", [])
        except Exception as e:
            print(f"Error fetching seat availability: {e}")
            return []

    # ---------------------- Policies & Logs ---------------------- #
    def load_policies(self):
        try:
            with open(self.policy_file, "r") as f:
                self.policies = [p.strip() for p in f.read().split("\n\n") if p.strip()]
        except FileNotFoundError:
            self.policies = []

    def initialize_logs(self):
        try:
            with open(self.log_file, "r") as f:
                self.logs = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.logs = []

    def load_bookings(self):
        """
        Loads the bookings from the bookings.json file.
        """
        try:
            with open("data/booking.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    # ---------------------- Ollama LLM Request ---------------------- #
    def llm_request(self, messages: List[Dict[str, str]], max_tokens: int = 250) -> str:
        """
        Sends messages to Ollama and returns the response.
        Ollama uses a single prompt string, so we concatenate messages.
        """
        prompt = ""
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "user":
                prompt += f"User: {content}\n"
            else:
                prompt += f"Assistant: {content}\n"

        # Add instruction to keep responses short and concise
        prompt += "\nAssistant: Please reply in 1-2 short sentences. Be concise.\n"

        response = self.client.generate(model=self.model, prompt=prompt, options={"num_predict": max_tokens})
        return response.get("response", "").strip()

    # ---------------------- Intent & Slot Extraction ---------------------- #
    def classify_intent_and_extract_slots(self, message: str) -> Dict[str, any]:
        # Use embedding-based classifier for intent
        intent = classify_intent(message)
        # Simple slot extraction (regex-based)
        slots = {}
        pnr_match = re.search(r'[A-Z0-9]{6}', message.upper())
        if pnr_match:
            slots['pnr'] = pnr_match.group()
        date_match = re.search(r'\d{4}-\d{2}-\d{2}', message)
        if date_match:
            slots['date'] = date_match.group()
        flight_match = re.search(r'[A-Z]{2}\d{3,4}', message.upper())
        if flight_match:
            slots['flight_number'] = flight_match.group()
        return {"intent": intent, "slots": slots}

    # ---------------------- Slot Validation ---------------------- #
    def validate_slots(self, slots: Dict[str, str]) -> Dict[str, str]:
        validated = {}
        if 'pnr' in slots and slots['pnr'] is not None and re.fullmatch(r'[A-Z0-9]{6}', str(slots['pnr']).upper()):
            validated['pnr'] = str(slots['pnr']).upper()
        if 'date' in slots and slots['date'] is not None and re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(slots['date'])):
            validated['date'] = str(slots['date'])
        if 'flight_number' in slots and slots['flight_number'] is not None and re.fullmatch(r'[A-Z]{2}\d{3,4}', str(slots['flight_number']).upper()):
            validated['flight_number'] = str(slots['flight_number']).upper()
        return validated

    # ---------------------- Semantic Policy Search ---------------------- #
    def semantic_policy_search(self, query: str) -> str:
        if not self.policies:
            return "No policies available."
        prompt = f"""
        You are an airline assistant. Here are the company policies:
        {self.policies}
        Based on this user query: "{query}", return the most relevant policy.
        Respond with only the policy text, no extra explanation.
        """
        return self.llm_request([{"role": "user", "content": prompt}])

    # ---------------------- Task Execution ---------------------- #
    def execute_task(self, intent: str, slots: Dict[str, str], message: str) -> str:
        slots = self.validate_slots(slots)

        if intent == "Cancel Service" and 'pnr' in slots:
            return f"I've initiated the cancellation process for booking {slots['pnr']}. Refund within 5-7 business days."
        elif intent == "Flight Status":
            return f"Your flight status request is noted. Flight {slots.get('flight_number', '')} is on schedule."
        elif intent == "Seat Availability":
            available_seats = self.get_available_seats()
            if available_seats:
                return f"Currently, there are {len(available_seats)} seats available: {', '.join(available_seats)}."
            else:
                return "Sorry, no seats are currently available in first class."
        elif intent == "Policy Retrieval":
            return self.semantic_policy_search(message)
        elif intent == "Cancel Trip" and 'seat' in slots:
            # Example: user tries to book a seat
            seat = slots['seat']
            available_seats = self.get_available_seats()
            if seat in available_seats:
                # Book the seat (demo: not actually writing to booking.json)
                return f"Seat {seat} is available and has been booked for you."
            else:
                return f"Seat {seat} is not available for booking as it's already occupied. Please choose another seat."
        else:
            # General queries handled by LLM
            prompt = f"""
            You are an airline assistant. The user asked: "{message}".
            Use previous conversation context to respond helpfully.
            """
            return self.llm_request(self.conversation_history + [{"role": "user", "content": prompt}])

    # ---------------------- Response Generation ---------------------- #
    def generate_response(self, intent: str, task_result: str) -> str:
        responses = {
            "Cancel Service": "I understand you want to cancel your flight. " + task_result,
            "Flight Status": "Regarding your flight status: " + task_result,
            "Seat Availability": "Seat availability info: " + task_result,
            "Policy Retrieval": task_result,
            "General": task_result
        }
        return responses.get(intent, task_result)

    # ---------------------- Message Processing ---------------------- #
    def process_message(self, message: str) -> str:
        start_time = time.time()
        parsed = self.classify_intent_and_extract_slots(message)
        intent = parsed.get("intent", "General")
        slots = parsed.get("slots", {})
        task_result = self.execute_task(intent, slots, message)
        response = self.generate_response(intent, task_result)
        response_time = time.time() - start_time

        # Add to conversation memory for multi-turn context
        self.conversation_history.append({"role": "user", "content": message})
        self.conversation_history.append({"role": "assistant", "content": response})

        self.log_query(message, intent, response_time)
        return response

    # ---------------------- Logging ---------------------- #
    def log_query(self, message: str, intent: str, response_time: float):
        log_entry = {
            "timestamp": time.time(),
            "message": message,
            "intent": intent,
            "response_time": response_time
        }
        self.logs.append(log_entry)
        with open(self.log_file, "w") as f:
            json.dump(self.logs, f, indent=2)

    # ---------------------- Analytics ---------------------- #
    def get_analytics(self):
        if not self.logs:
            return {
                "total_queries": 0,
                "queries_by_intent": {},
                "avg_response_time": 0.0,
                "tickets_booked": 0,
                "tickets_canceled": 0
            }

        total_queries = len(self.logs)
        queries_by_intent = {}
        total_response_time = 0.0
        for log in self.logs:
            intent = log["intent"]
            queries_by_intent[intent] = queries_by_intent.get(intent, 0) + 1
            total_response_time += log["response_time"]

        # Filter intents to include only the four default ones
        filtered_intents = {
            intent: count
            for intent, count in queries_by_intent.items()
            if intent in ["Book Flight", "Cancel Service", "Seat Availability", "Flight Status"]
        }

        # Count tickets booked and canceled
        try:
            with open("data/booking.json", "r") as f:
                bookings = json.load(f)
        except FileNotFoundError:
            bookings = {}

        tickets_booked = sum(1 for booking in bookings.values() if booking.get("status") == "Confirmed")
        tickets_canceled = sum(1 for booking in bookings.values() if booking.get("status") == "Canceled")

        return {
            "total_queries": total_queries,
            "queries_by_intent": filtered_intents,
            "avg_response_time": total_response_time / total_queries,
            "tickets_booked": tickets_booked,
            "tickets_canceled": tickets_canceled
        }

    # ---------------------- Flight Booking ---------------------- #
    def book_flight(self, flight_number: str, passenger_name: str, contact: str, departure: str, arrival: str, departure_time: str):
        """
        Books a flight by adding it to the bookings.json file.
        """
        try:
            with open("data/booking.json", "r") as f:
                bookings = json.load(f)
        except FileNotFoundError:
            bookings = {}

        # Generate a unique PNR
        pnr = f"PNR{len(bookings) + 1:06}"
        
        # Add the new booking
        bookings[pnr] = {
            "pnr": pnr,
            "passenger_name": passenger_name,
            "flight_number": flight_number,
            "departure": departure,
            "arrival": arrival,
            "departure_time": departure_time,
            "seat": None,  # Seat assignment can be added later
            "status": "Confirmed"
        }

        # Write back to the file
        with open("data/booking.json", "w") as f:
            json.dump(bookings, f, indent=2)

        return pnr
