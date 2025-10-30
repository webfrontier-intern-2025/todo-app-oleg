from pathlib import Path
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.crud.todo import list_todos
from app.core.settings import settings

BASE_DIR = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = BASE_DIR / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def fmt_date(value: Optional[datetime], fmt: str = "%Y-%m-%d %H:%M") -> str:
    return value.strftime(fmt) if value else ""


templates.env.filters["fmt_date"] = fmt_date
router = APIRouter(prefix="/ui", tags=["UI"])


@router.get("/todos", response_class=HTMLResponse)
async def show_todos(request: Request, db: Session = Depends(get_db)):
    todos = list_todos(db)
    return templates.TemplateResponse(
        "todos.html",
        {
            "request": request,
            "todos": todos,
            "api_prefix": settings.API_VER_STR,
        },
    )
