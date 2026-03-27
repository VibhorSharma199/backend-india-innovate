"""
Application configuration settings.
"""

from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# Static images directory
IMAGES_DIR = BASE_DIR / "images"

# CORS settings – update origins to match your frontend URL
CORS_ORIGINS = [
    "http://localhost:3000",   # Next.js dev server
    "http://localhost:5173",   # Vite dev server
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

# Simulated AI processing delay (seconds)
AI_PROCESSING_DELAY: float = 1.2
