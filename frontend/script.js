const API_URL = "http://127.0.0.1:5000/alerts";

// Fetch alerts from backend
async function fetchAlerts() {
    const res = await fetch(API_URL);
    const alerts = await res.json();

    const container = document.getElementById("alerts");
    container.innerHTML = "";
    alerts.forEach(a => {
        const div = document.createElement("div");
        div.className = `alert ${a.level.toLowerCase()}`;
        div.innerHTML = `<b>${a.level}:</b> ${a.message} <i>(${a.timestamp})</i>`;
        container.appendChild(div);
    });
}

// Add new alert
async function addAlert() {
    const message = document.getElementById("message").value;
    const level = document.getElementById("level").value;

    await fetch(API_URL, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message, level})
    });

    fetchAlerts();
}

// Load alerts on page load
fetchAlerts();