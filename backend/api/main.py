
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from .temperature_measurement import TemperatureMeasurement
from .measurement_service import MeasurementService

app = FastAPI(
    title="Outdoor Temperature API",
    description="API for receiving and retrieving outdoor temperature measurements."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=400,
        content={"detail": "Invalid measurement data. Please check the submitted values."}
    )

service = MeasurementService()


@app.get("/")
def root():
    return {"message": "Outdoor Temperature API is running"}


@app.post(
    "/api/measurements/outdoor/temperature/",
    summary="Add an outdoor temperature measurement",
    description="Receives and validates an outdoor temperature measurement.",
    responses={
        400: {
            "description": "Invalid measurement data."
        }
    }
)
def add_measurement(measurement: TemperatureMeasurement):
    return service.add_measurement(measurement)

@app.get(
    "/api/measurements/outdoor/temperature/",
    summary="Get the latest outdoor temperature measurement",
    description="Returns the latest measurement, or a message if no measurement has been received yet.",
    responses={
        200: {
            "description": "Returns the latest measurement or a message if no measurement exists."
        }
    }
)
def get_latest_measurement():
    measurement = service.get_latest_measurement()

    if measurement is None:
        return {"message": "No temperature measurement has been received yet."}

    return measurement

