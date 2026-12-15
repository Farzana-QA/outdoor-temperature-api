
const apiUrl = "http://127.0.0.1:8001/api/measurements/outdoor/temperature/";

async function getTemperature() {
    const response = await fetch(apiUrl);
    const data = await response.json();

    if (data.value !== undefined) {
        document.getElementById("temperature").textContent =
            data.value + " " + data.unit;

        document.getElementById("measurement-info").textContent =
            "Device: " + data.deviceId + " | Time: " + data.timestamp;

        document.getElementById("status").textContent = "";
    } else {
        document.getElementById("temperature").textContent = "--";
        document.getElementById("measurement-info").textContent = "";
        document.getElementById("status").textContent = data.message;
    }
}

document.getElementById("refresh-button").addEventListener("click", getTemperature);

// Get temperature when the page loads
getTemperature();

// Refresh every 10 seconds
setInterval(getTemperature, 10000);
