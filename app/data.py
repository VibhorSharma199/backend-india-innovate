"""
Hardcoded pollution image dataset (simulates a database / AI output store).

Each entry maps to a physical file inside the top-level /images directory.
Pollution levels and recommendations are "pre-classified" by the simulated
AI model.
"""

from .models import PollutionLevel
from .utils import get_recommendation

# --------------------------------------------------------------------------- #
# Raw seed data                                                                 #
# --------------------------------------------------------------------------- #

_RAW_DATA = [
    # --- Hazardous images ---------------------------------------------------
    {"id": 1, "filename": "haz1.jpeg", "level": PollutionLevel.HAZARDOUS},
    {"id": 2, "filename": "haz2.jpeg", "level": PollutionLevel.HAZARDOUS},
    {"id": 3, "filename": "haz3.jpeg", "level": PollutionLevel.HAZARDOUS},
    # --- Moderate images ----------------------------------------------------
    {"id": 4, "filename": "med1.jpeg", "level": PollutionLevel.MODERATE},
    {"id": 5, "filename": "med2.jpeg", "level": PollutionLevel.MODERATE},
    # --- Safe images --------------------------------------------------------
    {"id": 6, "filename": "safe1.jpeg", "level": PollutionLevel.SAFE},
    {"id": 7, "filename": "safe2.jpeg", "level": PollutionLevel.SAFE},
    {"id": 8, "filename": "safe3.jpeg", "level": PollutionLevel.SAFE},
    {"id": 9, "filename": "safe4.jpeg", "level": PollutionLevel.SAFE},
]


def build_image_records(base_url: str) -> list[dict]:
    """
    Attach the full image URL and recommendation to each raw record.

    Args:
        base_url: The server's base URL, e.g. ``http://localhost:8000``.

    Returns:
        List of dicts ready to be validated by ``PollutionImageResponse``.
    """
    records = []
    for item in _RAW_DATA:
        records.append(
            {
                "id": item["id"],
                "filename": item["filename"],
                "image_url": f"{base_url}/static/{item['filename']}",
                "pollution_level": item["level"],
                "recommendation": get_recommendation(item["level"]),
            }
        )
    return records
