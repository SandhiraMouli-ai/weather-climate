import json
from urllib.request import urlopen
from urllib.error import URLError

def fetch_weather(city):
    # Open-Meteo geocoding API: no API key required.
    url = "https://geocoding-api.open-meteo.com/v1/search?name=" + city.replace(" ", "%20") + "&count=1"
    with urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode())
    if not data.get("results"):
        raise ValueError("City not found")
    place = data["results"][0]
    lat, lon = place["latitude"], place["longitude"]
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"
    with urlopen(weather_url, timeout=10) as response:
        weather = json.loads(response.read().decode())["current"]
    return place["name"], weather

if __name__ == "__main__":
    city = input("City: ").strip()
    try:
        name, current = fetch_weather(city)
        print(name, "-", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
    except (URLError, TimeoutError, ValueError, KeyError) as error:
        print("Could not retrieve weather:", error)
