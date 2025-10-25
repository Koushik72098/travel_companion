# Travel Companion CLI
Your all-in-one command-line assistant for weather, places, translation, and currency — built for real-world travelers.


OVERVIEW:
Travel Companion CLI is a modular Python application that helps users plan and navigate their travels with ease. It integrates multiple real-time APIs to provide:

-  Current weather updates
-  Nearby tourist attractions
-  Language translation
-  Currency conversion

Built with production-grade logging, centralized error handling, and secure credential management.


FEATURES:
-  Modular architecture with separate API clients
-  Centralized error handling using decorators
-  Secure API key management via `.env`
-  Real-time data from WeatherAPI, Geoapify, ExchangeRate, and OpenL
-  CLI orchestration with intuitive user prompts.


TECHNOLOGIES USED:
- Python 3.14
- Requests
- Dotenv
- Logging
- JSON
- Geoapify, WeatherAPI, ExchangeRate API, OpenL Translate (via RapidAPI)


USAGE:
Run the app:
   python main.py

Follow the CLI prompts to:
- Get weather for any city
- Discover nearby places
- Translate text to any language
- Convert currencies in real time


PROJECT STRUCTURE:
travel_companion/
├── api_clients/
│   ├── weather.py
│   ├── places.py
│   ├── currency.py
│   ├── translate.py
├── utils/
│   └── error_handling.py
├── main.py
├── .env.example
├── .gitignore
├── README.md


FUTURE ENHANCEMENTS:
- Add hotel and flight search modules
- Integrate retry logic for flaky APIs
- Add CLI flags using `argparse` or `click`
- Build a GUI 


ACKNOWLEDGMENTS:
- WeatherAPI
- Geoapify
- ExchangeRate API
- OpenL Translate


APIKEY EXAMPLE .env:
weather_api_keys="your_key"
places_api_keys="your_key"
currency_api_key="your_key"
translate_api="your_key"
