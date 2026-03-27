"""
Application entry-point.

Initialises FastAPI, mounts static files, registers routers, and configures
CORS.  Run with:

    uvicorn app.main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .config import CORS_ORIGINS, IMAGES_DIR
from .router import router

# --------------------------------------------------------------------------- #
# FastAPI application                                                           #
# --------------------------------------------------------------------------- #

app = FastAPI(
    title="AI Pollution Monitoring API",
    description=(
        "A dummy FastAPI backend that simulates an AI pipeline for "
        "classifying pollution levels from images."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# --------------------------------------------------------------------------- #
# CORS – allow the React / Next.js frontend to call the API                    #
# --------------------------------------------------------------------------- #

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------------------------------- #
# Static files – serve /images/* at /static/*                                  #
# --------------------------------------------------------------------------- #

# Ensure the images directory exists at startup (creates it if absent)
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=str(IMAGES_DIR)), name="static")

# --------------------------------------------------------------------------- #
# Routers                                                                       #
# --------------------------------------------------------------------------- #

app.include_router(router)


# --------------------------------------------------------------------------- #
# Health-check                                                                  #
# --------------------------------------------------------------------------- #

@app.get("/", tags=["Health"])
async def root():
    """Simple health-check endpoint."""
    return {"status": "ok", "message": "AI Pollution Monitoring API is running 🚀"}
