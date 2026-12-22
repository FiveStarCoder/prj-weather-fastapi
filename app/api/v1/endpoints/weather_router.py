from fastapi import APIRouter, HTTPException

# custom imports
from app.models import WeatherAPIPayload, AirQualityPayload

from .weather_core_api import WeatherCoreAPI

router = APIRouter() # it is a mini-fastapi instance. Router is used to separate different endpoints ie for different classes
airquality_router = APIRouter() # used for air quality



@router.post("/fetch")
def get_weather(payload: WeatherAPIPayload):
    # call to the main logic of the weather API. This is a placeholder for now.
    try:
            response = WeatherCoreAPI().get_weather(payload)
            return response

    except ValueError as e:
        return {"error": f"Error Occured: {str(e)}"}
        
@airquality_router.post('/fetch')
def get_air_quality(payload: AirQualityPayload):
        # Payload contains lat, long and current attributes

        # call to the main logic of the weather API. This is a placeholder for now.
        try:
                response = WeatherCoreAPI().get_air_quality(payload)
                return response
        except ValueError as e:
                return {"error": f"Error Occured: {str(e)}"}





# @router.get("/today")
# def get_today_weather() -> dict[str, str]:
#     return {"message": "Today is sunny."}
