# AI Pollution Monitoring - Backend

A **production-ready dummy FastAPI backend** that simulates an AI pipeline
for classifying pollution levels from images.

---

## 📁 Project Structure

```
backend-india-innovate/
├── app/
│   ├── __init__.py      # Package marker
│   ├── config.py        # Global settings (CORS, delay, paths)
│   ├── data.py          # Hardcoded image + classification dataset
│   ├── main.py          # FastAPI app factory (CORS, static files, router)
│   ├── models.py        # Pydantic schemas + PollutionLevel enum
│   ├── router.py        # API endpoints
│   └── utils.py         # Recommendation helper
├── images/              # Pollution images served as static files
│   ├── pollution_1.jpg
│   ├── ...
│   └── pollution_8.jpg
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### 1. Create & activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the development server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

| URL | Description |
|-----|-------------|
| `http://localhost:8000/` | Health check |
| `http://localhost:8000/api/images` | **Main endpoint** – all images with classification |
| `http://localhost:8000/static/pollution_1.jpg` | Serve a specific image |
| `http://localhost:8000/docs` | Swagger UI |
| `http://localhost:8000/redoc` | ReDoc documentation |

---

## 📡 API Reference

### `GET /api/images`

Returns all pollution images with AI classification and recommendations.

> ⏱ Simulates **~1.2 s** of AI model inference delay.

#### Example Response

```json
[
  {
    "id": 1,
    "filename": "pollution_1.jpg",
    "image_url": "http://localhost:8000/static/pollution_1.jpg",
    "pollution_level": "Hazardous",
    "recommendation": "Avoid outdoor exposure, wear mask, immediate action needed"
  },
  {
    "id": 2,
    "filename": "pollution_2.jpg",
    "image_url": "http://localhost:8000/static/pollution_2.jpg",
    "pollution_level": "Moderate",
    "recommendation": "Limit prolonged exposure, stay cautious"
  },
  {
    "id": 3,
    "filename": "pollution_3.jpg",
    "image_url": "http://localhost:8000/static/pollution_3.jpg",
    "pollution_level": "Safe",
    "recommendation": "Air quality is good"
  }
]
```

---

## ⚙️ Configuration (`app/config.py`)

| Variable | Default | Purpose |
|---|---|---|
| `CORS_ORIGINS` | `localhost:3000`, `localhost:5173` | Allowed frontend origins |
| `AI_PROCESSING_DELAY` | `1.2` | Simulated model inference time (s) |

To add a new allowed frontend origin, append it to `CORS_ORIGINS`.

---

## 🧩 Pollution Levels & Recommendations

| Level | Recommendation |
|---|---|
| **Hazardous** | Avoid outdoor exposure, wear mask, immediate action needed |
| **Moderate** | Limit prolonged exposure, stay cautious |
| **Safe** | Air quality is good |

---

## 🖼 Replacing Placeholder Images

Drop real pollution photos into the `images/` directory with the same
filenames (`pollution_1.jpg` … `pollution_8.jpg`).  No code changes needed.
