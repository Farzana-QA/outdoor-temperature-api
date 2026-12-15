
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from .temperature_measurement import TemperatureMeasurement
from .measurement_service import MeasurementService

app = FastAPI(
    title="Outdoor Temperature API",
    description="API for receiving and retrieving outdoor temperature measurements."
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


@app.post("/api/measurements/outdoor/temperature/")
def add_measurement(measurement: TemperatureMeasurement):
    return service.add_measurement(measurement)


@app.get("/api/measurements/outdoor/temperature/")
def get_latest_measurement():
    measurement = service.get_latest_measurement()

    if measurement is None:
        return {"message": "No temperature measurement has been received yet."}

    return measurement

