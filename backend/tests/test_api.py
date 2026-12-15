
import pytest
from fastapi.testclient import TestClient

from api.main import app, service

client = TestClient(app)

def create_valid_measurement_data():
    return {
        "deviceId": "temp-outside-01",
        "type": "temperature",
        "location": "outside",
        "value": -2.5,
        "unit": "°C",
        "timestamp": "2026-12-15T09:00:00+01:00"
    }

@pytest.fixture(autouse=True)
def reset_measurements():
    """Reset stored measurements before and after each test."""
    service.latest_measurement = None
    yield
    service.latest_measurement = None


def test_post_valid_measurement_returns_measurement():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "outside",
            "value": -2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    assert response.status_code == 200
    assert response.json()["deviceId"] == "temp-outside-01"
    assert response.json()["value"] == -2.5
    assert response.json()["unit"] == "°C"
    assert "id" in response.json()

def test_get_latest_measurement_returns_stored_measurement():
    client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "outside",
            "value": -2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    response = client.get("/api/measurements/outdoor/temperature/")

    assert response.status_code == 200
    assert response.json()["deviceId"] == "temp-outside-01"
    assert response.json()["value"] == -2.5



def test_get_latest_measurement_when_no_measurement_exists():
    response = client.get("/api/measurements/outdoor/temperature/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "No temperature measurement has been received yet."
    }

    
def test_post_measurement_with_empty_device_id_returns_400():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": " ",
            "type": "temperature",
            "location": "outside",
            "value": 2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Invalid measurement data. Please check the submitted values."
    )


def test_invalid_measurement_does_not_overwrite_latest_measurement():
    valid_response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "outside",
            "value": -2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    original_id = valid_response.json()["id"]

    invalid_response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": " ",
            "type": "temperature",
            "location": "outside",
            "value": 5.0,
            "unit": "°C",
            "timestamp": "2026-12-15T10:00:00+01:00"
        }
    )

    latest_response = client.get("/api/measurements/outdoor/temperature/")

    assert invalid_response.status_code == 400
    assert latest_response.json()["id"] == original_id
    assert latest_response.json()["value"] == -2.5


def test_post_measurement_with_invalid_value_returns_400():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "outside",
            "value": "not-a-number",
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    assert response.status_code == 400
    assert "detail" in response.json()


def test_post_measurement_with_wrong_type_returns_400():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "humidity",
            "location": "outside",
            "value": 2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    assert response.status_code == 400


def test_post_measurement_with_wrong_location_returns_400():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "inside",
            "value": 2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    assert response.status_code == 400


def test_post_measurement_with_wrong_unit_returns_400():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "outside",
            "value": 2.5,
            "unit": "F",
            "timestamp": "2026-12-15T09:00:00+01:00"
        }
    )

    assert response.status_code == 400


def test_post_measurement_without_timezone_returns_400():
    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json={
            "deviceId": "temp-outside-01",
            "type": "temperature",
            "location": "outside",
            "value": 2.5,
            "unit": "°C",
            "timestamp": "2026-12-15T09:00:00"
        }
    )

    assert response.status_code == 400


def test_post_measurement_without_device_id_returns_400():
    measurement = create_valid_measurement_data()
    del measurement["deviceId"]

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_without_type_returns_400():
    measurement = create_valid_measurement_data()
    del measurement["type"]

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_without_location_returns_400():
    measurement = create_valid_measurement_data()
    del measurement["location"]

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_without_value_returns_400():
    measurement = create_valid_measurement_data()
    del measurement["value"]

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_without_unit_returns_400():
    measurement = create_valid_measurement_data()
    del measurement["unit"]

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_without_timestamp_returns_400():
    measurement = create_valid_measurement_data()
    del measurement["timestamp"]

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_with_empty_string_device_id_returns_400():
    measurement = create_valid_measurement_data()
    measurement["deviceId"] = ""

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400


def test_post_measurement_with_invalid_timestamp_returns_400():
        
        
    measurement = create_valid_measurement_data()
    measurement["timestamp"] = "not-a-valid-timestamp"

    response = client.post(
        "/api/measurements/outdoor/temperature/",
        json=measurement
    )

    assert response.status_code == 400