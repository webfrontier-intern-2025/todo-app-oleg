from pathlib import Path
import json
from logging import config

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware

from app.core.settings import settings
from app.api.api_router import router as api_router
from app.ui.ui_router import router as ui_router

app = FastAPI(title=settings.PROJECT_NAME)

log_file = Path(settings.LOGGING_CONF)
if log_file.exists():
    with log_file.open(encoding="utf-8") as f:
        config.dictConfig(json.load(f))

if settings.BACKEND_CORS_ORIGINS:
    origins = [
        item.strip()
        for item in str(settings.BACKEND_CORS_ORIGINS).split(",")
        if item.strip()
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.middleware("http")
async def no_cache_for_html(request, call_next):
    response = await call_next(request)
    content_type = response.headers.get("content-type", "")
    if "text/html" in content_type:
        response.headers["Cache-Control"] = "no-store, max-age=0, must-revalidate"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
    return response


@app.get("/")
def read_root():
    return {
        "status": "ok",
        "message": "アプリは起動中です",
        "project": settings.PROJECT_NAME,
        "api_version": settings.API_VER_STR,
    }


@app.get(f"{settings.API_VER_STR}/health")
def health_check():
    return {"status": "healthy", "detail": "OKです"}


app.include_router(api_router)
app.include_router(ui_router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
