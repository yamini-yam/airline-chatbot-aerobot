# Airline Chatbot Runbook

This runbook provides instructions for setting up, running, and troubleshooting the Airline Customer Support Chatbot.

---

## Table of Contents
1. [Setup Instructions](#setup-instructions)
2. [Running the Application](#running-the-application)
3. [Testing the Application](#testing-the-application)
4. [Troubleshooting](#troubleshooting)

---

## Setup Instructions

### Prerequisites
- Python 3.10 or higher
- Node.js and npm
- FastAPI
- React

### Backend Setup
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Frontend Setup
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install Node.js dependencies:
   ```bash
   npm install
   ```

---

## Running the Application

### Start the Backend
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

### Start the Frontend
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Start the React development server:
   ```bash
   npm start
   ```

---

## Testing the Application

### Backend
- Use tools like Postman or cURL to test the API endpoints.
- Example: Test the `/chat` endpoint:
  ```bash
  curl -X POST http://127.0.0.1:8000/chat -H "Content-Type: application/json" -d '{"text": "Book a flight"}'
  ```

### Frontend
- Open the application in your browser at `http://localhost:3000`.
- Interact with the chatbot interface to test functionality.

---

## Troubleshooting

### Common Issues

#### Backend
- **Issue**: `ModuleNotFoundError`
  - **Solution**: Ensure all dependencies are installed using `pip install -r requirements.txt`.

- **Issue**: `Address already in use`
  - **Solution**: Stop any process using port 8000 or run the server on a different port:
    ```bash
    uvicorn main:app --reload --port 8080
    ```

#### Frontend
- **Issue**: `npm start` fails
  - **Solution**: Ensure Node.js and npm are installed. Run `npm install` to reinstall dependencies.

---

For further assistance, refer to the project documentation or contact the development team.