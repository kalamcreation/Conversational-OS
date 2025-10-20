import requests
import pandas as pd
import os
from datetime import datetime

def generate_report():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 23.8103,
        "longitude": 90.4125,
        "hourly": "temperature_2m,precipitation",
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame({
            "Time": data["hourly"]["time"],
            "Temperature": data["hourly"]["temperature_2m"],
            "Precipitation": data["hourly"]["precipitation"]
        })
        os.makedirs("reports", exist_ok=True)
        filename = f"reports/daily_report_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
        df.to_csv(filename, index=False)
        return f"✅ Report saved successfully as: {filename}"
    else:
        return "❌ Failed to generate report."
