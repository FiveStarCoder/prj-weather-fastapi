
from fastapi import FastAPI


from app.api.v1.router import api_router # includes all the routers
from app.core.config import settings # meta data

# import models
from .models import WeatherAPIPayload, AirQualityPayload


# import routers funcions directly (recommended, lightning fast)
from app.api.v1.endpoints import weather_router




app = FastAPI(
    title=settings.project_name,
    version=settings.version,
    description="A professional weather API built with FastAPI.",
    debug=settings.debug,
)



app.include_router(api_router, prefix=settings.api_v1_prefix) # include all the routers


# get weather route
@app.get('/weather')
def get_weather(payload: WeatherAPIPayload):
    # call to the weather api router...
    
    response = weather_router.get_weather(payload) # call directly to the router function

    
    return response

@app.get('/air')
def get_air_quality(payload: AirQualityPayload):
    # call to the air quality api router...
    
    response = weather_router.get_air_quality(payload) # call directly to the router function
    
    return response




@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
