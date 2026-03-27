"""
API router – all pollution image endpoints live here.
"""

import asyncio

from fastapi import APIRouter, File, HTTPException, Request, UploadFile
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from .config import AI_PROCESSING_DELAY
from .data import build_image_records
from .matcher import find_closest_match
from .models import PollutionImageResponse, PollutionLevel

router = APIRouter(prefix="/api", tags=["Pollution Images"])

# --------------------------------------------------------------------------- #
# Response schema for the analyze endpoint                                      #
# --------------------------------------------------------------------------- #

class AnalyzeResponse(BaseModel):
    matched_filename: str
    image_url: str
    pollution_level: PollutionLevel
    recommendation: str
    confidence: float          # 0–100 %
    hamming_distance: int      # 0 = exact match, higher = less similar


# --------------------------------------------------------------------------- #
# Endpoints                                                                     #
# --------------------------------------------------------------------------- #

@router.get(
    "/images",
    response_model=list[PollutionImageResponse],
    summary="Get all pollution images with AI classification",
    response_description="A list of pollution images with level & recommendation",
)
async def get_images(request: Request) -> list[PollutionImageResponse]:
    """
    Simulate an AI pipeline:
    1. Accept the request.
    2. Wait ``AI_PROCESSING_DELAY`` seconds (simulates model inference time).
    3. Return the pre-classified pollution image records.
    """
    await asyncio.sleep(AI_PROCESSING_DELAY)
    base_url = str(request.base_url).rstrip("/")
    records = build_image_records(base_url)
    return [PollutionImageResponse(**rec) for rec in records]


@router.post(
    "/analyze",
    response_model=AnalyzeResponse,
    summary="Upload an image and get its pollution classification",
    response_description="Closest match from the image library with pollution level",
)
async def analyze_image(
    request: Request,
    file: UploadFile = File(..., description="Image file to classify (JPEG/PNG)"),
) -> AnalyzeResponse:
    """
    **Live image analysis pipeline:**

    1. Accept an uploaded image (JPEG / PNG / WEBP).
    2. Simulate AI inference delay.
    3. Compute a perceptual hash of the upload.
    4. Compare against all reference images in `/images/`.
    5. Return the pollution level of the closest match plus a confidence score.
    """
    # Basic content-type guard
    if file.content_type not in ("image/jpeg", "image/png", "image/webp", "image/jpg"):
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported file type '{file.content_type}'. Upload a JPEG or PNG.",
        )

    image_bytes = await file.read()
    if not image_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    # Simulate AI processing
    await asyncio.sleep(AI_PROCESSING_DELAY)

    try:
        result = find_closest_match(image_bytes)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    base_url = str(request.base_url).rstrip("/")
    result["image_url"] = f"{base_url}/static/{result['matched_filename']}"

    return AnalyzeResponse(**result)
