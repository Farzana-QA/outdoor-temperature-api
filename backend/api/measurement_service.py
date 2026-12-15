
from .temperature_measurement import TemperatureMeasurement


class MeasurementService:
    def __init__(self) -> None:
        self.latest_measurement: TemperatureMeasurement | None = None

    def add_measurement(self, measurement: TemperatureMeasurement) -> TemperatureMeasurement:
        self.latest_measurement = measurement
        return measurement

    def get_latest_measurement(self) -> TemperatureMeasurement | None:
        return self.latest_measurement
