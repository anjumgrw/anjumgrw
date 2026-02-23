from pydantic import BaseModel


class Settings(BaseModel):
    geofence_radius_meters: float = 100.0


settings = Settings()
