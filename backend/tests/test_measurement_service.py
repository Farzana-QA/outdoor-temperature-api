from api.measurement_service import MeasurementService
from api.temperature_measurement import TemperatureMeasurement


def create_measurement(value):
    return TemperatureMeasurement(
        deviceId="temp-outside-01",
        type="temperature",
        location="outside",
        value=value,
        unit="°C",
        timestamp="2026-12-15T09:00:00+01:00"
    )


def test_get_latest_measurement_returns_none_when_empty():
    service = MeasurementService()

    assert service.get_latest_measurement() is None


def test_add_measurement_stores_measurement():
    service = MeasurementService()
    measurement = create_measurement(-2.5)

    service.add_measurement(measurement)

    assert service.get_latest_measurement() == measurement


def test_new_measurement_replaces_previous_measurement():
    service = MeasurementService()
    first_measurement = create_measurement(-2.5)
    second_measurement = create_measurement(3.0)

    service.add_measurement(first_measurement)
    service.add_measurement(second_measurement)

    assert service.get_latest_measurement() == second_measurement