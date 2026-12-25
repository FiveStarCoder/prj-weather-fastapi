from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr
from functools import lru_cache # ensures the env file is read once and cached.



class Settings(BaseSettings):
    project_name: str = "Weather API"
    version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    debug: bool = False
    API_KEY_NAME: str = "MYWEATHERAPI"
    API_KEY: SecretStr # hashes the api key when printed or logged somewhere

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

@lru_cache # read the env file once and cache it for future use
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
