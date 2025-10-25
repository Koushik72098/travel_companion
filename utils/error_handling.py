import logging
import requests
import json

#logging configure

logging.basicConfig(filename="app_logs.log",level = logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s'
                    )

def handle_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args,**kwargs)
        except requests.exceptions.RequestException as e:
            logging.error(f"Network error in {func.__name__}: {e}")
            return f"Network error: {e}"

        except json.JSONDecodeError as e:
            logging.error(f"JSON decode error in {func.__name__}: {e}")
            return "Failed to parse json response"

        except ValueError as e:
            logging.error(f"Value error in {func.__name__}: {e}")
            return f"Value error: {e}"

        except requests.exceptions.HTTPError as e:
            logging.error(f"HTTP error in {func.__name__}: {e}")
            return f" HTTP error: {e}"

        except Exception as e:
            logging.error(f"Unexpected error in {func.__name__}: {e}", exc_info=True)
            return "Unexpected error"

    return wrapper

