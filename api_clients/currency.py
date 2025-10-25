import os
import requests
from utils.error_handling import handle_errors
import json
from dotenv import load_dotenv
import logging

load_dotenv()
api_key = os.getenv("currency_api_key")

@handle_errors
def currency_exchange(from_currency, to_currency, amount):

    logging.info("Calling currency_exchange function")

    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"
    response = requests.get(url)
    response.raise_for_status()

    logging.info("URL processed in currency_exchange func")

    data = response.json()

    logging.info("Received json data")

    rate = data["conversion_rates"][to_currency]
    return f"{amount} {from_currency} is equivalent to {amount*rate} {to_currency} "


