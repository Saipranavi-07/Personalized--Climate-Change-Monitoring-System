import requests

def get_lat_lon(city):
    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": city,
        "format": "json"
    }

    headers = {
        "User-Agent": "climate-app"
    }

    try:
        response = requests.get(url, params=params, headers=headers)
        data = response.json()

        if len(data) == 0:
            return None, None

        lat = float(data[0]['lat'])
        lon = float(data[0]['lon'])

        return lat, lon

    except:
        return None, None