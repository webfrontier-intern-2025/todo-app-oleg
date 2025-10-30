from fastapi import APIRouter
from app.core.settings import settings
from app.api.todo import router as todo_router

router = APIRouter(prefix=settings.API_VER_STR, tags=["API"])
router.include_router(todo_router)
