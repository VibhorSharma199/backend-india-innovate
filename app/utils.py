"""
Utility / helper functions.
"""

from .models import PollutionLevel

# --------------------------------------------------------------------------- #
# Recommendation mapping                                                        #
# --------------------------------------------------------------------------- #

_RECOMMENDATIONS: dict[PollutionLevel, str] = {
    PollutionLevel.HAZARDOUS: (
        "Avoid outdoor exposure, wear mask, immediate action needed"
    ),
    PollutionLevel.MODERATE: (
        "Limit prolonged exposure, stay cautious"
    ),
    PollutionLevel.SAFE: (
        "Air quality is good"
    ),
}


def get_recommendation(level: PollutionLevel) -> str:
    """Return the recommendation string for a given pollution level."""
    return _RECOMMENDATIONS[level]
