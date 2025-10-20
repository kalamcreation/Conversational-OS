import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 23.8103,
        "longitude": 90.4125,
        "current_weather": True
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        weather = data["current_weather"]
        return (
            f"📍 Dhaka Weather Update:\n"
            f"🌡 Temperature: {weather['temperature']}°C\n"
            f"💨 Windspeed: {weather['windspeed']} km/h\n"
            f"⏰ Time: {weather['time']}\n"
        )
    else:
        return "❌ Failed to fetch weather data."
