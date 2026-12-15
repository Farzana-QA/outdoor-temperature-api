from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel, Field, FiniteFloat, field_validator


class TemperatureMeasurement(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    deviceId: str
    type: str
    location: str
    value: FiniteFloat
    unit: str
    timestamp: datetime

    
    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("deviceId cannot be empty or whitespace")
        return value

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: str) -> str:
        if value != "temperature":
            raise ValueError("type must be temperature")
        return value

    @field_validator("location")
    @classmethod
    def validate_location(cls, value: str) -> str:
        if value != "outside":
            raise ValueError("location must be outside")
        return value

    @field_validator("unit")
    @classmethod
    def validate_unit(cls, value: str) -> str:
        if value != "°C":
            raise ValueError("unit must be °C")
        return value

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("timestamp must include timezone information")
        return value