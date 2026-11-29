# SWYNEX Python API Project

A command-line Weather Checker that consumes a public API (Open-Meteo). Enter a city name and the app shows the current weather.

## APIs Used
- Open-Meteo Geocoding API: finds the location of a city
- Open-Meteo Forecast API: gets the current weather (no API key required)

## Features
- Fetches live weather data from a public API
- Input validation (no empty names, letters only)
- Error handling for unknown cities, network problems, timeouts and bad API responses
- No external libraries needed (uses urllib and json)

## How to Run
1. Install Python 3
2. Download or clone this repository
3. Connect to the internet
4. Run: python weather_app.py
5. Enter a city name (for example: Chennai). Type q to quit.

## Learnings
Learned how to call a REST API from Python, parse JSON data, and handle validation and errors in a real application.
