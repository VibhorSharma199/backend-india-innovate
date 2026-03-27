"""
Pydantic models (schemas) used across the application.
"""

from enum import Enum
from pydantic import BaseModel, HttpUrl


class PollutionLevel(str, Enum):
    """Allowed pollution classification levels."""
    HAZARDOUS = "Hazardous"
    MODERATE = "Moderate"
    SAFE = "Safe"


class PollutionImageResponse(BaseModel):
    """Shape of a single image entry returned by the API."""
    id: int
    filename: str
    image_url: str          # full URL served via /static
    pollution_level: PollutionLevel
    recommendation: str

    model_config = {"from_attributes": True}
