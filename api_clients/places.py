import os
import requests
from dotenv import load_dotenv
import logging
from utils.error_handling import handle_errors

load_dotenv()
api_key = os.getenv("places_api_keys")

@handle_errors
def getting_places(city):

    logging.info("Calling getting_places function")

    geo_url = f"https://api.geoapify.com/v1/geocode/search?text={city}&apiKey={api_key}"
    geo_resp = requests.get(geo_url)
    geo_resp.raise_for_status()

    coords = geo_resp.json()["features"][0]["geometry"]["coordinates"]
    lon, lat = coords

    # fetch places

    places_url = (
        f"https://api.geoapify.com/v2/places?"
        f"categories=tourism&filter=circle:{lon},{lat},20000&limit=5&apiKey={api_key}"
    )
    places_resp = requests.get(places_url)
    places_resp.raise_for_status()
    data = places_resp.json()

    logging.info("Got JSON inside Calling getting_places function")

    return [
        {
            "name": f["properties"]["name"],
            "address": f["properties"]["formatted"]
        }
        for f in data["features"]
    ]
