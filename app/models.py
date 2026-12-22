# define the pydantic models for validating the payload

from pydantic import BaseModel, ConfigDict


class WeatherAPIPayload(BaseModel):
    latitude: float
    longitude: float

    # Allow completely dynamic extra parameters (like hourly, current, daily, etc.)
    model_config = ConfigDict(extra='allow')

    def to_dict(self) -> dict:
        """Helper to merge core parameters and dynamic user parameters into a single payload."""
        # model_dump() gets the validated core fields, model_extra gets everything else
        base_data = self.model_dump()
        if self.model_extra:
            base_data.update(self.model_extra)
        return base_data

class AirQualityPayload(BaseModel):
    latitude: float
    longitude: float

    # Allow completely dynamic extra parameters (like hourly, current, daily, etc.)
    model_config = ConfigDict(extra='allow')

    def to_dict(self) -> dict:
        """Helper to merge core parameters and dynamic user parameters into a single payload."""
        # model_dump() gets the validated core fields, model_extra gets everything else
        base_data = self.model_dump()
        if self.model_extra:
            base_data.update(self.model_extra)
        return base_data


if __name__ == "__main__":
    # creats models instances
    model1 = WeatherAPIPayload(**{
        "latitude": "37.7749",
            "longitude": -122.4194,
            "hourly": ["temperature_2m"]
    })

    print(model1.to_dict())

    