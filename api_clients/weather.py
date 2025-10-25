import os
import requests
from dotenv import load_dotenv
import logging
from utils.error_handling import handle_errors

load_dotenv()
api_key = os.getenv("weather_api_keys")

@handle_errors
def weather_data(city):
    logging.info(f"Calling weather_data with city: {city}")

    base_url = "http://api.weatherapi.com/v1"
    endpoint = "/current.json"
    url = f"{base_url}{endpoint}?key={api_key}&q={city}"

    response = requests.get(url)
    response.raise_for_status()

    logging.info(f"Received response for {city}: {response.status_code}")

    data = response.json()

    logging.info(f"Parsed weather data for {city}")

    return {
        "location": data["location"]["name"],
        "temperature": data["current"]["temp_c"],
        "condition": data["current"]["condition"]["text"]
    }




