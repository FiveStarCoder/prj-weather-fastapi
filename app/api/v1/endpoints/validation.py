"""This module validates the necessary information for an api request"""

class WeatherPayloadValidator:
    def __init__(self, payload:dict):
        self.payload = payload

        self.API_VARIABLES = weather_params = {
        "latitude": None,
        "longitude": None,

        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "dew_point_2m",
            "apparent_temperature",
            "precipitation_probability",
            "precipitation",
            "rain",
            "showers",
            "snowfall",
            "snow_depth",
            "weather_code",
            "pressure_msl",
            "surface_pressure",
            "cloud_cover",
            "cloud_cover_low",
            "cloud_cover_high",
            "cloud_cover_mid",
            "visibility",
            "evapotranspiration",
            "et0_fao_evapotranspiration",
            "vapour_pressure_deficit",
            "wind_speed_10m",
            "wind_speed_80m",
            "wind_speed_120m",
            "wind_speed_180m",
            "wind_direction_10m",
            "wind_direction_80m",
            "wind_direction_120m",
            "wind_direction_180m",
            "wind_gusts_10m",
            "temperature_80m",
            "temperature_120m",
            "temperature_180m",
            "soil_temperature_0cm",
            "soil_temperature_6cm",
            "soil_temperature_18cm",
            "soil_temperature_54cm",
            "soil_moisture_0_to_1cm",
            "soil_moisture_1_to_3cm",
            "soil_moisture_3_to_9cm",
            "soil_moisture_9_to_27cm",
            "soil_moisture_27_to_81cm"
                    ],
            
            }


        
    def validate(self):
        # # Implement your validation logic here
        # if not isinstance(self.payload, dict):
        #     raise ValueError("Payload must be a dictionary")
        
        # convert the payload to dict
        self.payload = self.payload.to_dict() if not isinstance(self.payload, dict) else self.payload
        validation_errors = []

        
        # Check if the values of the parameters are valid
        for param, value in self.payload.items():
            # if param not in self.API_VARIABLES:
            #     validation_errors.append(f"Invalid parameter: {param}")
                
            # Add more validation rules as needed for each parameter
            if param == "latitude":
                if not isinstance(value, (int, float)) or not (-90 <= value <= 90):
                    validation_errors.append("Latitude must be a number between -90 and 90.")
            if param == "longitude":
                if not isinstance(value, (int, float)) or not (-180 <= value <= 180):
                    validation_errors.append("Longitude must be a number between -180 and 180.")

            if param not in ["latitude", "longitude"] and param in self.API_VARIABLES:
                # check the values of the parameter
                match = []
                match = [p for p in value if p not in self.API_VARIABLES[param]]
                if match:
                        validation_errors.append(f"Invalid values for {param}: {', '.join(match)}")
              
        if validation_errors:
            raise ValueError("OOP! There might be problem/s in your payload url:\n" + "\n".join(validation_errors))

        # Add more validation rules as needed
        ...

class AirQualityPayloadValidator:
    def __init__(self, payload:dict):
            self.payload = payload
    
            self.API_VARIABLES = weather_params = {
            "latitude": None,
            "longitude": None,
    
            "current": ["pm10","pm2_5", "us_aqi", "ozone"] # allowed parameters in payload
                
                }

            

    def validate(self):
        # # Implement your validation logic here
        # if not isinstance(self.payload, dict):
        #     raise ValueError("Payload must be a dictionary")
        
        # convert the payload to dict
        self.payload = self.payload.to_dict() if not isinstance(self.payload, dict) else self.payload
        validation_errors = []

        
        # Check if the values of the parameters are valid
        for param, value in self.payload.items():
            # if param not in self.API_VARIABLES:
            #     validation_errors.append(f"Invalid parameter: {param}")
                
            # Add more validation rules as needed for each parameter
            if param == "latitude":
                if not isinstance(value, (int, float)) or not (-90 <= value <= 90):
                    validation_errors.append("Latitude must be a number between -90 and 90.")
            if param == "longitude":
                if not isinstance(value, (int, float)) or not (-180 <= value <= 180):
                    validation_errors.append("Longitude must be a number between -180 and 180.")

            if param not in ["latitude", "longitude"] and param in self.API_VARIABLES:
                # check the values of the parameter
                match = []
                match = [p for p in value if p not in self.API_VARIABLES[param]]
                if match:
                        validation_errors.append(f"Invalid values for {param}: {', '.join(match)}")
                
        if validation_errors:
            raise ValueError("OOP! There might be problem/s in your payload url:\n" + "\n".join(validation_errors))

        # Add more validation rules as needed
        ...

# NOTES: These two classes above are mostly Identical , Refactoring/Optimization in Future.


if __name__ == "__main__":
    # Example usage
    payload = {
        "latitude": 37.7749,
        "longitude": -122.4194,
        "hourly": ["temperature_2m", "relative_humidity_2m"]
    }

    validator = WeatherPayloadValidator(payload)
    try:
        validator.validate()
        print("Payload is valid.")
    except ValueError as e:
        print(str(e))
        