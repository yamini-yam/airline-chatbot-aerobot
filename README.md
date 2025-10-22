# Airline Customer Support Chatbot

A hackathon-ready airline customer support chatbot with a FastAPI backend and React frontend. The chatbot can handle flight bookings, cancellations, seat availability, and policy inquiries.

## Features

- Flight booking status retrieval
- Flight cancellation handling
- Seat availability checking
- Policy information retrieval
- Intent-based response generation
- Real-time chat interface
- Analytics dashboard with charts
- Query logging and analysis

## Updated Features

- **Flight Booking**: Users can book flights by providing mandatory details such as name, contact, flight number, departure, arrival, and departure time. Bookings are saved in `booking.json`.
- **Flight Cancellation**: Users can cancel flights, and the booking is removed from `booking.json`.
- **Seat Availability**: Seat availability is fetched dynamically using an external API.
- **Analytics Dashboard**: Displays:
  - Total queries
  - Queries by intent (e.g., Book Flight, Cancel Service, Seat Availability, Flight Status)
  - Number of tickets booked
  - Number of tickets canceled

## Project Structure

```
airline-chatbot/
├── backend/
│ ├── main.py           # FastAPI application with updated endpoints
│ ├── chatbot.py        # Chatbot logic with booking, cancellation, and analytics
│ ├── data/
│ │ ├── booking.json    # Stores booking data
│ │ └── logs.json       # Stores query logs
│ ├── policy.txt        # Airline policies
│ └── requirements.txt  # Python dependencies
├── frontend/
│ ├── package.json
│ ├── src/
│ │ ├── App.jsx
│ │ ├── components/
│ │ │ ├── ChatBox.jsx
│ │ │ └── Dashboard.jsx
│ │ └── services/api.js
└── README.md
```

## Setup Instructions

### Backend Setup

1. Create a Python virtual environment:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

The backend will be available at http://localhost:8000

### Frontend Setup

1. Install Node.js dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Start the React development server:
   ```bash
   npm start
   ```

The frontend will be available at http://localhost:3000

## API Endpoints

- `GET /flight/booking?pnr=PNR123` - Get booking details
- `POST /flight/cancel?pnr=PNR123` - Cancel a flight
- `POST /flight/available_seats?flight_id=201` - Check available seats
- `POST /chat` - Send a message to the chatbot
- `GET /analytics` - Get usage analytics

## Sample Chatbot Queries

- "What's the status of my flight PNR123?"
- "I want to cancel my booking XYZ789"
- "Are there any available seats on flight 201?"
- "What's your pet travel policy?"
- "Can you help me with baggage rules?"

## Features to Add

1. User authentication
2. Real booking integration
3. Payment processing
4. Email notifications
5. Multi-language support

## Technical Details

- **Backend**: FastAPI with Python 3.8+
- **Frontend**: React 18 with hooks
- **State Management**: React useState and useEffect
- **API Communication**: Axios
- **Charts**: Recharts
- **Styling**: CSS with Flexbox

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT