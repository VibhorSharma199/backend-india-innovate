"""
Image matcher service.

At startup, pre-computes a perceptual hash (pHash) for every image in the
/images directory.  When a new image is uploaded, its hash is compared against
all stored hashes via Hamming distance.  The image with the smallest distance
is considered the best match and its pollution level is returned.
"""

import io
from pathlib import Path

import imagehash
from PIL import Image

from .config import IMAGES_DIR
from .data import _RAW_DATA
from .models import PollutionLevel

# --------------------------------------------------------------------------- #
# Build the index at import time (once per server start)                        #
# --------------------------------------------------------------------------- #

# Map filename → (PollutionLevel, pHash)
_IMAGE_INDEX: dict[str, tuple[PollutionLevel, imagehash.ImageHash]] = {}


def _build_index() -> None:
    """Precompute perceptual hashes for every image in the dataset."""
    level_map: dict[str, PollutionLevel] = {
        item["filename"]: item["level"] for item in _RAW_DATA
    }
    for entry in _RAW_DATA:
        path: Path = IMAGES_DIR / entry["filename"]
        if not path.exists():
            continue
        try:
            with Image.open(path) as img:
                h = imagehash.phash(img)
            _IMAGE_INDEX[entry["filename"]] = (entry["level"], h)
        except Exception as exc:
            print(f"[matcher] Warning: could not hash {path}: {exc}")


_build_index()


# --------------------------------------------------------------------------- #
# Public API                                                                    #
# --------------------------------------------------------------------------- #

def find_closest_match(image_bytes: bytes) -> dict:
    """
    Match an uploaded image against the pre-built index.

    Args:
        image_bytes: Raw bytes of the uploaded image file.

    Returns:
        dict with keys: matched_filename, pollution_level, recommendation,
        confidence (0–100), hamming_distance.
    """
    from .utils import get_recommendation  # avoid circular import

    if not _IMAGE_INDEX:
        raise RuntimeError(
            "Image index is empty. Make sure images are present in the "
            f"'{IMAGES_DIR}' directory and the server was restarted."
        )

    with Image.open(io.BytesIO(image_bytes)) as img:
        upload_hash = imagehash.phash(img)

    best_file: str = ""
    best_level: PollutionLevel = PollutionLevel.SAFE
    best_dist: int = 999

    for filename, (level, stored_hash) in _IMAGE_INDEX.items():
        dist = upload_hash - stored_hash   # Hamming distance (0 = identical)
        if dist < best_dist:
            best_dist = dist
            best_file = filename
            best_level = level

    # Convert distance → 0-100 confidence (pHash is 64-bit, max diff = 64)
    MAX_HASH_BITS = 64
    confidence = round((1 - best_dist / MAX_HASH_BITS) * 100, 1)

    return {
        "matched_filename": best_file,
        "pollution_level": best_level,
        "recommendation": get_recommendation(best_level),
        "confidence": confidence,
        "hamming_distance": best_dist,
    }
