from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# =========================
# CONFIG
# =========================
WEATHER_API_KEY = os.environ.get("WEATHER_API_KEY")

# =========================
# WEATHER FETCH
# =========================
def get_weather(city):
    if not WEATHER_API_KEY:
        return None

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data.get("cod") != 200:
        return None

    temp = round(data["main"]["temp"], 1)

    # =========================
    # SMART WEATHER ADVICE 🔥
    # =========================
    if temp > 35:
        advice = "⚠️ Too hot! Stay hydrated"
    elif temp < 15:
        advice = "🥶 Cold! Wear warm clothes"
    else:
        advice = "🌤️ Weather is pleasant"

    return {
        "location": data["name"],
        "temp": temp,
        "feels": round(data["main"]["feels_like"], 1),
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind": round(data["wind"]["speed"] * 3.6, 1),
        "rain": round(data.get("rain", {}).get("1h", 0), 1),
        "condition": data["weather"][0]["description"].title(),
        "icon": data["weather"][0]["icon"],
        "advice": advice   # 👈 added here
    }

# =========================
# AGRICULTURE INTELLIGENCE 
# =========================
def agri_analysis(w):
    temp = w["temp"]
    humidity = w["humidity"]
    rain = w["rain"]
    wind = w["wind"]

    soil_moisture = min(100, int((humidity * 0.6) + (rain * 4)))

    if soil_moisture > 70:
        soil = "Rich & Moist"
    elif soil_moisture > 40:
        soil = "Moderate"
    else:
        soil = "Dry & Weak"

    if 22 <= temp <= 35 and soil_moisture >= 50:
        growth = "Excellent growth conditions"
    elif 15 <= temp < 22:
        growth = "Moderate growth conditions"
    else:
        growth = "Stressful for crops"

    irrigation = "Not required today" if rain > 5 or soil_moisture > 70 else "Recommended"

    alerts = []
    if temp > 38:
        alerts.append("Heat stress risk")
    if temp < 12:
        alerts.append("Cold stress risk")
    if wind > 25:
        alerts.append("Strong wind – crop damage risk")

    return {
        "moisture": soil_moisture,
        "soil": soil,
        "growth": growth,
        "irrigation": irrigation,
        "alerts": alerts
    }

# =========================
# ROUTE
# =========================
@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    agri = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")
        weather = get_weather(city)

        if weather is None:
            error = "❌ City not found or API error. Please try again."
        else:
            agri = agri_analysis(weather)

    return render_template(
        "dashboard.html",
        weather=weather,
        agri=agri,
        error=error
    )

# =========================
# RUN
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port) 