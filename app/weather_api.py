import requests

def get_lat_lon(city):
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        data = requests.get(url, timeout=5).json()

        if "results" not in data or len(data["results"]) == 0:
            return None

        return data["results"][0]["latitude"], data["results"][0]["longitude"]

    except:
        return None


def get_weather(city):
    try:
        coords = get_lat_lon(city)

        if coords is None:
            return None

        lat, lon = coords

        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        data = requests.get(url, timeout=5).json()

        return data["current_weather"]

    except:
        return None
