# Flask Weather App

A small web application built with Flask that fetches live weather data from OpenWeatherMap API and displays it in the browser.

## Features
- Search weather by city name
- Shows temperature, feels-like, humidity, wind speed and condition
- Simple, clean UI
- Error handling for invalid city names and network issues

## Tech / Tools
- Python 3
- Flask
- requests
- OpenWeatherMap API

## Setup (local)

1. Clone or download the repo.
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Get an API key from OpenWeatherMap (free): https://openweathermap.org/api  
4. Set the API key in your environment (Linux/macOS):
```bash
export OPENWEATHER_API_KEY=your_api_key_here
```
On Windows (PowerShell):
```powershell
$env:OPENWEATHER_API_KEY='your_api_key_here'
```

Alternatively create a `.env` file and load with python-dotenv (example omitted for brevity).

5. Run the app:
```bash
python app.py
```

6. Open http://127.0.0.1:5000 in your browser and search for a city.

## What to include when you list this project on your resume
**Flask Weather App** — Live weather web app using OpenWeatherMap API. Technologies: Python, Flask, REST API, JSON parsing, HTML/CSS, requests.

