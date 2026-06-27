# 🌦️ Python Weather Application

Simple and interactive console-based Python app for fetching live weather data for any city worldwide via APIs.

---

## 🚀 Key Features
- Geocoding search - takes any city name from a user as an input and automatically discovers its geographical coordinates (latitude and longitude) using the Open-Meteo Geocoding API.
- Live weather data - fetches live values of temperature and wind speed.
- Alerts - provides dynamic advice depending on weather conditions (warns you about heatstroke or extreme wind speed, for example).
- Robust error handling - deals gracefully with typos or non-existing cities.

---

## 🛠️ Technologies & APIs Used
* Language - Python 3
* Libraries - `requests`, `json`.
* APIs: 
   [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api);
   [Open-Meteo Weather Forecast API](https://open-meteo.com/en/docs).

---

## 💻 Running Locally

1. Make sure Python is installed on your computer.
2. Install the necessary `requests` library if it is not installed yet:
   ```bash
   pip install requests