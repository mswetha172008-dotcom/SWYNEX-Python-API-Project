import json
import urllib.error
import urllib.parse
import urllib.request

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Fog", 51: "Light drizzle", 53: "Drizzle",
    55: "Heavy drizzle", 61: "Light rain", 63: "Rain", 65: "Heavy rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow",
    80: "Rain showers", 81: "Rain showers", 82: "Heavy rain showers",
    95: "Thunderstorm",
}


def fetch_json(url, params):
    """Call the API and return the JSON response."""
    full_url = f"{url}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(full_url, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Server error: {e.code}")
    except urllib.error.URLError:
        raise RuntimeError("Network problem. Check your internet connection.")
    except TimeoutError:
        raise RuntimeError("The request timed out. Try again.")
    except json.JSONDecodeError:
        raise RuntimeError("Received invalid data from the API.")


def get_valid_city():
    """Ask for a valid city name. Return None if the user quits."""
    while True:
        city = input("Enter city name (or q to quit): ").strip()
        if city.lower() == "q":
            return None
        if not city:
            print("City name cannot be empty.")
        elif not all(ch.isalpha() or ch in " -." for ch in city):
            print("Please use letters only.")
        else:
            return city


def find_city(city):
    """Use the geocoding API to get the location of a city."""
    data = fetch_json(GEOCODE_URL, {"name": city, "count": 1})
    results = data.get("results")
    if not results:
        raise ValueError(f"City '{city}' not found.")
    place = results[0]
    return (place["name"], place.get("country", ""),
            place["latitude"], place["longitude"])


def get_weather(lat, lon):
    """Get the current weather for a location."""
    data = fetch_json(WEATHER_URL, {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
    })
    current = data.get("current_weather")
    if not current:
        raise RuntimeError("Weather data is not available.")
    return current


def show_weather(name, country, current):
    """Print the weather details."""
    description = WEATHER_CODES.get(current["weathercode"], "Unknown")
    print(f"\nWeather in {name}, {country}")
    print(f"Condition   : {description}")
    print(f"Temperature : {current['temperature']} C")
    print(f"Wind speed  : {current['windspeed']} km/h")
    print(f"Time        : {current['time']}\n")


def main():
    print("--- Weather Checker (Open-Meteo API) ---")
    while True:
        city = get_valid_city()
        if city is None:
            print("Goodbye!")
            break
        try:
            name, country, lat, lon = find_city(city)
            current = get_weather(lat, lon)
            show_weather(name, country, current)
        except ValueError as e:
            print(e)
        except RuntimeError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
