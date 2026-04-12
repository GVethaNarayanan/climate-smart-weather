<<<<<<< HEAD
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

    return {
        "location": data["name"],
        "temp": round(data["main"]["temp"], 1),
        "feels": round(data["main"]["feels_like"], 1),
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind": round(data["wind"]["speed"] * 3.6, 1),
        "rain": round(data.get("rain", {}).get("1h", 0), 1),
        "condition": data["weather"][0]["description"].title(),
        "icon": data["weather"][0]["icon"]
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
            error = "Unable to fetch weather. Check city name or API key."
        else:
            agri = agri_analysis(weather)

    return render_template(
        "index.html",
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

=======
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# =====================================
# CONFIG
# =====================================
WEATHER_API_KEY = "96a542e6afa110f050f34a6ec851878d"   # <-- put your OpenWeatherMap API key


# =====================================
# WEATHER FETCH (CITY ONLY)
# =====================================
def get_weather_by_city(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
    )
    data = requests.get(url).json()

    if data.get("cod") != 200:
        return None

    weather = {
        "location": data["name"],
        "temp": round(data["main"]["temp"], 1),
        "feels": round(data["main"]["feels_like"], 1),
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind": round(data["wind"]["speed"] * 3.6, 1),  # km/h
        "rain": round(data.get("rain", {}).get("1h", 0), 1),
        "condition": data["weather"][0]["description"].title(),
        "icon": data["weather"][0]["icon"]
    }

    return weather


# =====================================
# AGRICULTURE INTELLIGENCE ENGINE
# =====================================
def analyze_agriculture(weather):
    temp = weather["temp"]
    humidity = weather["humidity"]
    rain = weather["rain"]
    wind = weather["wind"]

    # Soil moisture estimation (virtual sensor)
    soil_moisture = min(100, int((humidity * 0.6) + (rain * 4)))

    # Soil quality
    if soil_moisture > 70:
        soil_quality = "Rich & Moist"
    elif soil_moisture > 40:
        soil_quality = "Moderate"
    else:
        soil_quality = "Dry & Weak"

    # Crop growth condition
    if 22 <= temp <= 35 and soil_moisture >= 50:
        growth = "Excellent growth conditions"
    elif 15 <= temp < 22:
        growth = "Moderate growth conditions"
    else:
        growth = "Stressful for crops"

    # Irrigation advice
    if rain > 5 or soil_moisture > 70:
        irrigation = "Irrigation not required today"
    else:
        irrigation = "Irrigation recommended"

    # Alerts
    alerts = []
    if temp > 38:
        alerts.append("Heat stress risk")
    if temp < 12:
        alerts.append("Cold stress risk")
    if wind > 25:
        alerts.append("Strong wind – crop damage risk")

    return {
        "moisture": soil_moisture,
        "soil": soil_quality,
        "growth": growth,
        "irrigation": irrigation,
        "alerts": alerts
    }


# =====================================
# MAIN ROUTE
# =====================================
@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    agri = None
    error = None

    if request.method == "POST":
        try:
            city = request.form["city"]
            weather = get_weather_by_city(city)

            if weather is None:
                error = "Unable to fetch weather. Please check the city name."
            else:
                agri = analyze_agriculture(weather)

        except Exception as e:
            print(e)
            error = "Something went wrong. Please try again."

    return render_template(
        "index.html",
        weather=weather,
        agri=agri,
        error=error
    )


# =====================================
# RUN APP
# =====================================
if __name__ == "__main__":
    app.run(debug=True)
>>>>>>> 5b07de993a2c583b080661d37a3dd8fe9a0b1796
