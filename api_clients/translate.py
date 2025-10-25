import requests
import os
from utils.error_handling import handle_errors
from dotenv import load_dotenv
import logging

load_dotenv()
api_key = os.getenv("translate_api")

@handle_errors
def translation(text, target_ln):

    logging.info("Calling translate function")

    base_url = "https://openl-translate.p.rapidapi.com/translate" 
    headers = { 
    "Content-Type": "application/json", 
    "x-rapidapi-host": "openl-translate.p.rapidapi.com", 
    "x-rapidapi-key": api_key
    } 
    payload = { 
    "target_lang": target_ln,
     "text": text 
     } 
    response = requests.post(base_url, json = payload, headers = headers )

    logging.info("Data sent to translate api")

    data = response.json()
    return data["translatedText"]
