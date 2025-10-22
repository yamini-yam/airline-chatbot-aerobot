# intent_classifier.py
# Embedding-based intent classification for airline chatbot

from sentence_transformers import SentenceTransformer
import numpy as np

# Define intent descriptions
intents = {
    "Cancel Trip": "Customer wants to cancel an existing flight booking, cancel a reservation, or terminate a scheduled trip. Examples: 'I want to cancel my ticket', 'Please cancel my flight', 'I need to cancel my booking immediately'.",
    "Cancellation Policy": "Customer asks about rules, charges, penalties, or refund details for canceling a flight. Examples: 'What is your cancellation policy?', 'Tell me about refund rules', 'How much will I be charged if I cancel?', 'Can I get a refund if I cancel my flight?'.",
    "Carry On Luggage Faq": "Customer asks about hand luggage, cabin baggage, or carry-on restrictions. Includes questions about allowed items, weight limits, and number of bags. Examples: 'Can I carry a laptop in hand luggage?', 'Carry-on baggage limit?', 'What can I take in my cabin bag?'.",
    "Change Flight": "Customer wants to reschedule, modify, or move their flight to another date or time. Examples: 'I want to change my flight date', 'Can I reschedule my ticket?', 'Modify my booking for tomorrow', 'Shift my flight to another day'.",
    "Check In Luggage Faq": "Customer asks about checked baggage rules, maximum weight, number of bags, and restrictions. Examples: 'How many bags can I check in?', 'Check-in luggage policy?', 'Maximum allowed weight for checked baggage?'.",
    "Complaints": "Customer wants to report dissatisfaction or file a complaint about the airline service, flight experience, or staff. Examples: 'I want to file a complaint', 'I am unhappy with the service', 'Your flight staff was rude', 'Report a problem with my flight'.",
    "Damaged Bag": "Customer reports that their luggage or bag was damaged during travel, handling, or flight. Examples: 'My luggage was damaged', 'Broken suitcase after flight', 'Bag handle is broken', 'My bag got ruined during the flight'.",
    "Discounts": "Customer asks about promotional offers, discount codes, seasonal deals, or special pricing. Examples: 'Are there any offers?', 'Do you have promo codes?', 'Any festival deals?', 'Show me discounts for students'.",
    "Fare Check": "Customer wants to know ticket prices, compare fares, or check the cost of flights. Examples: 'Show me flight fares', 'Check ticket price to Delhi', 'Compare flight costs', 'What is the airfare to Mumbai?'.",
    "Flight Status": "Customer asks about the current status, delays, or timings of a flight. Examples: 'Is my flight delayed?', 'Check flight status', 'Track my flight', 'What time will my flight arrive?'.",
    "Flights Info": "Customer asks about available flights, schedules, or routes. Examples: 'Show available flights', 'List flights from Chennai to Delhi', 'Flights from New York to London', 'Display flight timetable'.",
    "Insurance": "Customer asks about travel insurance options, coverage, or how to add insurance to booking. Examples: 'Do you provide travel insurance?', 'Insurance policy details', 'Can I add insurance to my ticket?', 'Show travel insurance options'.",
    "Medical Policy": "Customer asks about carrying medicines, medical equipment, or health-related travel rules. Examples: 'Can I carry medicines?', 'Traveling with oxygen cylinders', 'Medical travel policy', 'Allowed medical equipment on flight'.",
    "Missing Bag": "Customer reports lost or missing luggage, or that baggage did not arrive. Examples: 'My bag is missing', 'I lost my luggage', 'Baggage not delivered', 'Report a missing suitcase'.",
    "Pet Travel": "Customer asks about rules for bringing pets on flights, including cats, dogs, or other animals. Examples: 'Can I bring my dog?', 'Pet travel policy', 'Are pets allowed on flights?', 'Rules for traveling with cats'.",
    "Prohibited Items Faq": "Customer asks about items not allowed on board, banned goods, or restricted items. Examples: 'Are scissors prohibited?', 'Can I carry perfume bottles?', 'List of banned items on flights', 'Prohibited carry-on items?'.",
    "Seat Availability": "Customer asks about available seats, class options, or remaining tickets on a flight. Examples: 'Show seat availability', 'Are there any seats left?', 'Check seats for tomorrow flight', 'Available seats in economy class?'.",
    "Sports Music Gear": "Customer asks about carrying sports equipment, musical instruments, or oversized items. Examples: 'Can I carry a guitar?', 'Sports equipment travel policy', 'Is cricket bat allowed in luggage?', 'Carry musical instruments on plane?'."
}

# Load pre-trained embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Compute embeddings for each intent description
intent_embeddings = {}
for intent_name, description in intents.items():
    intent_embeddings[intent_name] = model.encode(description)

def classify_intent(user_message):
    """Return the best-matching intent name for a user message."""
    user_emb = model.encode(user_message)
    similarity_scores = {}
    for intent_name, emb in intent_embeddings.items():
        cosine_sim = np.dot(user_emb, emb) / (np.linalg.norm(user_emb) * np.linalg.norm(emb))
        similarity_scores[intent_name] = cosine_sim
    predicted_intent = max(similarity_scores, key=similarity_scores.get)
    return predicted_intent

def classify_multi_intent(user_message, threshold=0.6):
    """Return all intents above a similarity threshold for a user message."""
    user_emb = model.encode(user_message)
    detected_intents = []
    for intent_name, emb in intent_embeddings.items():
        cosine_sim = np.dot(user_emb, emb) / (np.linalg.norm(user_emb) * np.linalg.norm(emb))
        if cosine_sim >= threshold:
            detected_intents.append((intent_name, cosine_sim))
    detected_intents.sort(key=lambda x: x[1], reverse=True)
    return [intent for intent, score in detected_intents]
