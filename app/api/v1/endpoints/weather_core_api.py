import openmeteo_requests

import pandas as pd
import requests_cache
from retry_requests import retry
import jsonify

# custom imports
from .validation import WeatherPayloadValidator, AirQualityPayloadValidator

class WeatherCoreAPI:
    def __init__(self):
        # Setup the Open-Meteo API client with cache and retry on error
        self.cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
        self.retry_session = retry(self.cache_session, retries = 5, backoff_factor = 0.2)
        # self.openmeteo = openmeteo_requests.Client(session = self.retry_session)

        self.url = "https://api.open-meteo.com/v1/forecast" # For weathe
        self.AIRRURL = 'https://air-quality-api.open-meteo.com/v1/air-quality' # for air quality


    def structure_response(self, response, payload):
        # Implement response structuring logic here
        # get the parameters from the payload
        # convert the payload to a dictionary as it is a pydantic model received from the request
        payload = payload.to_dict() if not isinstance(payload, dict) else payload
        
        parameters = [key.lower() for key in payload.keys() if key not in ["latitude", "longitude"]]

        reponse = {
            "latitude": response.get("latitude", None),
            "longitude": response.get("longitude", None),
            "elevation": response.get("elevation", None),
            "timezone": response.get("timezone", None),
            "timezone_abbreviation": response.get("timezone_abbreviation", None),
            "utc_offset_seconds": response.get("utc_offset_seconds", None),

        }

        for param, _ in payload.items():
            if param not in ["latitude", "longitude"]:
                reponse[param] = response.get(param, None)

        return response



    def get_weather(self, payload):
        # validate the weather payload
        try:
            WeatherPayloadValidator(payload).validate()

        except ValueError as e:
            raise ValueError(f"Invalid payload: {str(e)}")
        
        
        
        # Extract parameters from the payload
        # responses = self.openmeteo.weather_api(self.url, params = payload)
        import requests
        response = self.retry_session.get(self.url, params=payload)
        response = response.json()

        # Process first location. Add a for-loop for multiple locations or weather models
        # response = responses[0]

   
        response = self.structure_response(response, payload)

        return response
    
    def get_air_quality(self, payload):
        # validate the air quality payload
        try:
            AirQualityPayloadValidator(payload).validate()

        except ValueError as e:
            raise ValueError(f"Invalid payload: {str(e)}")
        
        # Extract parameters from the payload
        # responses = self.openmeteo.air_quality_api(self.url, params = payload)
        import requests
        response = self.retry_session.get(self.AIRRURL, params=payload)
        response = response.json()

        # Process first location. Add a for-loop for multiple locations or weather models
        # response = responses[0]

   
        response = self.structure_response(response, payload)

        return response
    

if __name__ == "__main__":
    payload = {
        "latitude": 37.7749,
        "longitude": -122.4194,
        "hourly": ["temperature_2m"]

    }

    weather_api = WeatherCoreAPI()
    try:
        response = weather_api.get_weather(payload)
        print(response)
        print("Weather data retrieved successfully.")

    except ValueError as e:
        print(str(e))


