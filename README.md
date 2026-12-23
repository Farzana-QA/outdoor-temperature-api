# Outdoor Temperature API

## 1. Project Description

This project is an Outdoor Temperature REST API developed using Python and FastAPI.

The API receives outdoor temperature measurements from ClimateRelay, validates the measurement data and stores the latest valid measurement in memory.

A simple frontend dashboard displays the latest outdoor temperature.

## 2. Project Structure

```text
outdoor-temperature-api/
│
├── backend/
│   ├── api/
│   │   ├── main.py
│   │   ├── measurement_service.py
│   │   └── temperature_measurement.py
│   │
│   └── tests/
│       ├── test_api.py
│       ├── test_measurement_service.py
│       └── test_temperature_measurement.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 3. Installation

Open the project folder in PowerShell.

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
py -m pip install -r requirements.txt
```

## 4. Start the API

Navigate to the backend folder:

```powershell
cd backend
```

Start the FastAPI server:

```powershell
uvicorn api.main:app --reload --port 8001
```

The API is available at:

http://127.0.0.1:8001

Swagger documentation:

http://127.0.0.1:8001/docs

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks that the API is running. |
| POST | `/api/measurements/outdoor/temperature/` | Receives an outdoor temperature measurement. |
| GET | `/api/measurements/outdoor/temperature/` | Returns the latest measurement. |

### Example POST request

```json
{
    "deviceId": "temp-outside-01",
    "type": "temperature",
    "location": "outside",
    "value": -2.5,
    "unit": "°C",
    "timestamp": "2026-12-15T14:00:00+01:00"
}
```

The API validates all required fields, accepts negative outdoor temperatures and requires a timestamp containing timezone information.

If no measurement has been received, the GET endpoint returns a message explaining that no measurement is available.

Invalid measurement data is rejected with an HTTP 400 response.

## 6. Automated Tests

The project uses pytest for automated testing.

There are three test files:

- `test_temperature_measurement.py` – tests measurement data validation.
- `test_measurement_service.py` – tests storing and retrieving measurements.
- `test_api.py` – tests API endpoints, HTTP responses and invalid requests.

Run the tests from the `backend` folder:

```powershell
py -m pytest -v
```

**Test result:** 27 tests passed.

The tests cover:

- Valid measurements.
- Missing required fields.
- Empty and whitespace device IDs.
- Invalid measurement values.
- Incorrect measurement types and locations.
- Incorrect units.
- Invalid timestamps and timestamps without timezone information.
- Ensuring invalid data does not overwrite the latest valid measurement.

## 7. Integration with ClimateRelay

ClimateRelay sends outdoor temperature measurements to the FastAPI endpoint:

```text
POST /api/measurements/outdoor/temperature/
```

To test the integration:

1. Start the FastAPI server.
2. Start ClimateRelay and configure it with the API endpoint.
3. Open the frontend dashboard using VS Code Live Server.
4. Check that the received temperature is displayed on the dashboard.

The dashboard automatically refreshes every 10 seconds.

## 8. Frontend Dashboard

The frontend is built using:

- HTML
- CSS
- JavaScript
- Bootstrap

JavaScript uses the Fetch API to retrieve the latest measurement from FastAPI and update the dashboard without reloading the page.

CORS is configured in FastAPI to allow communication between the frontend and backend during local development.

## 9. Architecture

The backend is divided into three files with separate responsibilities:

- **main.py:** Defines the FastAPI application and API endpoints.
- **temperature_measurement.py:** Defines the measurement model and validates incoming data using Pydantic.
- **measurement_service.py:** Handles storing and retrieving the latest measurement.

This structure separates API handling, data validation and business logic.

Measurements are stored in memory. They are not permanently saved and are cleared when the API server restarts.

## 10. AI Usage

ChatGPT was used for debugging and documentation during development. It also helped me solve the `httpx` and `httpx2` compatibility issue when setting up automated tests.