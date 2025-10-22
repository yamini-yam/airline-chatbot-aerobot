SEATMAP_URL = 'https://test.api.amadeus.com/v1/booking/seatmaps'

def get_seatmap(offer_id):
    """
    Fetch seatmap for a given flight offer ID using Amadeus API.
    Returns parsed list of available seats.
    """
    token = get_access_token()
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    payload = {"flightOffers": [{"id": offer_id}]}
    response = requests.post(SEATMAP_URL, headers=headers, json=payload)
    response.raise_for_status()
    seatmap_data = response.json()
    # Parse available seats from seatmap_data
    available_seats = []
    try:
        for seatmap in seatmap_data.get("data", []):
            for deck in seatmap.get("decks", []):
                for seat in deck.get("seats", []):
                    if seat.get("availability", {}).get("status") == "AVAILABLE":
                        available_seats.append(seat.get("number"))
    except Exception:
        pass
    return available_seats
import requests

AMADEUS_CLIENT_ID = 'PbF2JfzoJ3usZpyHuYF6vEQOMGCYUDqI'
AMADEUS_CLIENT_SECRET = 'otYM0fnvUOC6rn2n'
TOKEN_URL = 'https://test.api.amadeus.com/v1/security/oauth2/token'
FLIGHT_OFFERS_URL = 'https://test.api.amadeus.com/v2/shopping/flight-offers'

def get_access_token():
    response = requests.post(
        TOKEN_URL,
        data={
            'grant_type': 'client_credentials',
            'client_id': AMADEUS_CLIENT_ID,
            'client_secret': AMADEUS_CLIENT_SECRET
        }
    )
    response.raise_for_status()
    return response.json()['access_token']

def search_flights(origin, destination, departure_date, adults=1):
    token = get_access_token()
    headers = {'Authorization': f'Bearer {token}'}
    params = {
        'originLocationCode': origin,
        'destinationLocationCode': destination,
        'departureDate': departure_date,
        'adults': adults
    }
    response = requests.get(FLIGHT_OFFERS_URL, headers=headers, params=params)
    response.raise_for_status()
    return response.json()