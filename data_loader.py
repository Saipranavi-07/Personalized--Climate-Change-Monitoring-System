import requests
import pandas as pd

def fetch_climate_data(lat, lon):
    url = f"https://power.larc.nasa.gov/api/temporal/daily/point?parameters=T2M&community=AG&longitude={lon}&latitude={lat}&start=20100101&end=20201231&format=JSON"

    response = requests.get(url)
    data = response.json()

    temps = data['properties']['parameter']['T2M']

    df = pd.DataFrame(list(temps.items()), columns=['date', 'temperature'])
    df['temperature'] = pd.to_numeric(df['temperature'], errors='coerce')

    return df