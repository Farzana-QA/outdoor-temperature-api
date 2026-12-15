
import pytest
from datetime import datetime

from api.temperature_measurement import TemperatureMeasurement


def test_valid_outdoor_temperature_is_accepted():
    measurement = TemperatureMeasurement(
        deviceId="temp-outside-01",
        type="temperature",
        location="outside",
        value=-2.5,
        unit="°C",
        timestamp=datetime.fromisoformat("2026-12-15T09:00:00+01:00")
    )

    assert measurement.value == -2.5
    assert measurement.location == "outside"


def test_empty_device_id_is_rejected():
    with pytest.raises(ValueError):
        TemperatureMeasurement(
            deviceId=" ",
            type="temperature",
            location="outside",
            value=2.5,
            unit="°C",
            timestamp=datetime.fromisoformat("2026-12-15T09:00:00+01:00")
        )


def test_wrong_measurement_type_is_rejected():
    with pytest.raises(ValueError):
        TemperatureMeasurement(
            deviceId="temp-outside-01",
            type="humidity",
            location="outside",
            value=2.5,
            unit="°C",
            timestamp=datetime.fromisoformat("2026-12-15T09:00:00+01:00")
        )


def test_wrong_location_is_rejected():
    with pytest.raises(ValueError):
        TemperatureMeasurement(
            deviceId="temp-outside-01",
            type="temperature",
            location="inside",
            value=2.5,
            unit="°C",
            timestamp=datetime.fromisoformat("2026-12-15T09:00:00+01:00")
        )


def test_wrong_unit_is_rejected():
    with pytest.raises(ValueError):
        TemperatureMeasurement(
            deviceId="temp-outside-01",
            type="temperature",
            location="outside",
            value=2.5,
            unit="F",
            timestamp=datetime.fromisoformat("2026-12-15T09:00:00+01:00")
        )


def test_timestamp_without_timezone_is_rejected():
    with pytest.raises(ValueError):
        TemperatureMeasurement(
            deviceId="temp-outside-01",
            type="temperature",
            location="outside",
            value=2.5,
            unit="°C",
            timestamp=datetime.fromisoformat("2026-12-15T09:00:00")
        )

