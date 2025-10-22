from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import time
from typing import Dict, List, Optional
from chatbot import AdvancedLLMChatbot
from amadeus_api import search_flights

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chatbot
chatbot = AdvancedLLMChatbot()

# Add a new endpoint for Amadeus flight search
@app.get("/external/flight-offers")
async def external_flight_offers(
    origin: str = Query(..., description="Origin airport/city code, e.g. MAA"),
    destination: str = Query(..., description="Destination airport/city code, e.g. DEL"),
    departure_date: str = Query(..., description="Departure date YYYY-MM-DD"),
    adults: int = Query(1, description="Number of adults")
):
    """Search for available flights using Amadeus API."""
    try:
        data = search_flights(origin, destination, departure_date, adults)
        return data
    except Exception as e:
        return {"error": str(e)}

class Message(BaseModel):
    text: str

class Analytics(BaseModel):
    total_queries: int
    queries_by_intent: Dict[str, int]
    avg_response_time: float

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chatbot
chatbot = AdvancedLLMChatbot()

class Message(BaseModel):
    text: str

class Analytics(BaseModel):
    total_queries: int
    queries_by_intent: Dict[str, int]
    avg_response_time: float

# Load mock booking data
def load_bookings():
    try:
        with open("data/booking.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

@app.get("/flight/booking")
async def get_booking(pnr: str):
    bookings = load_bookings()
    if pnr not in bookings:
        raise HTTPException(status_code=404, detail="Booking not found")
    return bookings[pnr]

@app.post("/flight/cancel")
async def cancel_flight(pnr: str):
    bookings = load_bookings()
    if pnr not in bookings:
        raise HTTPException(status_code=404, detail="Booking not found")
    # Mock cancellation response
    return {
        "status": "cancelled",
        "pnr": pnr,
        "refund_amount": 450.00,
        "cancellation_date": "2025-10-22"
    }

@app.post("/flight/available_seats")
async def get_available_seats(flight_id: str):
    # Mock available seats response
    return {
        "flight_id": flight_id,
        "available_seats": ["12A", "12B", "14C", "15D", "18F"]
    }

@app.post("/chat")
async def chat(message: Message):
    start_time = time.time()
    parsed = chatbot.classify_intent_and_extract_slots(message.text)
    intent = parsed.get("intent", "General")
    slots = parsed.get("slots", {})

    if intent == "Book Flight":
        # Collect mandatory details for booking
        required_slots = ["name", "contact", "flight_number", "departure", "arrival", "departure_time"]
        missing_slots = [slot for slot in required_slots if slot not in slots or not slots[slot]]

        if missing_slots:
            response = f"Please provide the following details: {', '.join(missing_slots)}."
        else:
            pnr = chatbot.book_flight(
                flight_number=slots["flight_number"],
                passenger_name=slots["name"],
                contact=slots["contact"],
                departure=slots["departure"],
                arrival=slots["arrival"],
                departure_time=slots["departure_time"]
            )
            response = f"Flight booked successfully! Your PNR is {pnr}."

    elif intent == "Cancel Service" and "pnr" in slots:
        pnr = slots["pnr"]
        bookings = chatbot.load_bookings()
        if pnr in bookings:
            del bookings[pnr]
            with open("data/booking.json", "w") as f:
                json.dump(bookings, f, indent=2)
            response = f"Your booking with PNR {pnr} has been canceled."
        else:
            response = f"No booking found with PNR {pnr}."

    elif intent == "Seat Availability":
        flight_number = slots.get("flight_number") or "Please provide the flight number."
        if flight_number:
            available_seats = chatbot.get_seat_availability_from_api(flight_number)
            response = f"Available seats for flight {flight_number}: {', '.join(available_seats)}."
        else:
            response = "Please provide the flight number to check seat availability."

    else:
        response = chatbot.process_message(message.text)

    end_time = time.time()
    chatbot.log_query(message.text, intent, end_time - start_time)
    return {"response": response}

@app.get("/analytics")
async def get_analytics():
    analytics = chatbot.get_analytics()

    # Ensure no mock data is included in the analytics response
    filtered_intents = {
        intent: count
        for intent, count in analytics["queries_by_intent"].items()
        if count > 0  # Only include intents with actual queries
    }

    tickets_booked = sum(1 for booking in chatbot.load_bookings().values() if booking.get("status") == "Confirmed")
    tickets_canceled = sum(1 for booking in chatbot.load_bookings().values() if booking.get("status") == "Canceled")

    return {
        "total_queries": analytics["total_queries"],
        "queries_by_intent": filtered_intents,
        "tickets_booked": tickets_booked,
        "tickets_canceled": tickets_canceled,
        "avg_response_time": analytics["avg_response_time"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)