# ETL Pipeline Project
# Extracts real weather data, transforms it, and loads it into a SQLite database

import pandas as pd
import requests
import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime

# ============================================================
# EXTRACT - Pull real data from Open-Meteo API (no API key needed)
# ============================================================
def extract():
    print("📥 Extracting data from Open-Meteo API...")
    
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 28.6139,      # New Delhi
        "longitude": 77.2090,
        "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"],
        "timezone": "Asia/Kolkata",
        "forecast_days": 7
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    df = pd.DataFrame({
        "date": data["daily"]["time"],
        "temp_max": data["daily"]["temperature_2m_max"],
        "temp_min": data["daily"]["temperature_2m_min"],
        "precipitation": data["daily"]["precipitation_sum"]
    })
    
    print(f"✅ Extracted {len(df)} records\n")
    return df

# ============================================================
# TRANSFORM - Clean and enrich the data
# ============================================================
def transform(df):
    print("⚙️  Transforming data...")
    
    # Convert date column to datetime
    df["date"] = pd.to_datetime(df["date"])
    
    # Add new columns
    df["temp_avg"] = (df["temp_max"] + df["temp_min"]) / 2
    df["temp_range"] = df["temp_max"] - df["temp_min"]
    df["is_rainy"] = df["precipitation"] > 0
    df["day_of_week"] = df["date"].dt.day_name()
    
    # Round values
    df["temp_avg"] = df["temp_avg"].round(2)
    df["temp_range"] = df["temp_range"].round(2)
    
    print(f"✅ Transformation complete\n")
    print(df.to_string(index=False))
    print()
    return df

# ============================================================
# LOAD - Store into SQLite database
# ============================================================
def load(df):
    print("\n💾 Loading data into SQLite database...")
    
    conn = sqlite3.connect("weather_data.db")
    df.to_sql("weather_forecast", conn, if_exists="replace", index=False)
    conn.close()
    
    print("✅ Data loaded into weather_data.db\n")

# ============================================================
# VISUALIZE - Generate a report chart
# ============================================================
def visualize(df):
    print("📊 Generating visualization...")
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # Temperature chart
    ax1.plot(df["date"], df["temp_max"], 'r-o', label="Max Temp")
    ax1.plot(df["date"], df["temp_min"], 'b-o', label="Min Temp")
    ax1.plot(df["date"], df["temp_avg"], 'g--', label="Avg Temp")
    ax1.set_title("7-Day Temperature Forecast - New Delhi")
    ax1.set_ylabel("Temperature (°C)")
    ax1.legend()
    ax1.grid(True)
    
    # Precipitation chart
    ax2.bar(df["date"], df["precipitation"], color="skyblue")
    ax2.set_title("7-Day Precipitation Forecast")
    ax2.set_ylabel("Precipitation (mm)")
    ax2.grid(True)
    
    plt.tight_layout()
    plt.savefig("weather_report.png")
    plt.show()
    print("✅ Chart saved as weather_report.png\n")

# ============================================================
# MAIN - Run the pipeline
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 ETL PIPELINE STARTED")
    print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50 + "\n")
    
    raw_data = extract()
    transformed_data = transform(raw_data)
    load(transformed_data)
    visualize(transformed_data)
    
    print("=" * 50)
    print("✅ ETL PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 50)