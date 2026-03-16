# 🚀 ETL Pipeline - Weather Data Engineering

A real-world ETL (Extract, Transform, Load) pipeline that pulls live weather 
data from Open-Meteo API, transforms it, loads it into a SQLite database, 
and generates visualizations.

## 🛠️ Technologies Used
- Python 3.10
- Pandas (data transformation)
- SQLite (data storage)
- Matplotlib (visualization)
- Open-Meteo API (live weather data)

## 📊 Pipeline Stages
1. **Extract** - Fetches live 7-day weather forecast from Open-Meteo API
2. **Transform** - Cleans data, adds avg temp, temp range, rainfall flags
3. **Load** - Stores into SQLite database
4. **Visualize** - Generates temperature and precipitation charts

## 🚀 How to Run
1. Install dependencies: `pip install pandas requests matplotlib sqlalchemy`
2. Run: `python etl_pipeline.py`