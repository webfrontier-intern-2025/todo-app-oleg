from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.crud.todo import (
    list_todos,
    get_todo,
    create_todo,
    update_todo,
    delete_todo,
)
from app.schemas.todo import TodoRead, TodoCreate, TodoUpdate

router = APIRouter(prefix="/todo", tags=["todo"])


@router.get("/", response_model=List[TodoRead])
def list_todos_api(
    skip: int = 0,
    limit: int = 100,
    completed: bool | None = None,
    db: Session = Depends(get_db),
):
    return list_todos(db, skip=skip, limit=limit, completed=completed)


@router.get("/{todo_id}", response_model=TodoRead)
def get_todo_api(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo(db, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todoが見つかりません")
    return todo


@router.post("/", response_model=TodoRead, status_code=201)
def create_todo_api(payload: TodoCreate, db: Session = Depends(get_db)):
    return create_todo(db, content=payload.content, deadline=payload.deadline)


@router.put("/{todo_id}", response_model=TodoRead)
def update_todo_api(
    todo_id: int,
    payload: TodoUpdate,
    db: Session = Depends(get_db),
):
    todo = update_todo(
        db,
        todo_id=todo_id,
        content=payload.content,
        completed=payload.completed,
        deadline=payload.deadline,
    )
    if todo is None:
        raise HTTPException(status_code=404, detail="Todoが見つかりません")
    return todo


@router.delete("/{todo_id}", status_code=204)
def delete_todo_api(todo_id: int, db: Session = Depends(get_db)):
    ok = delete_todo(db, todo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Todoが見つかりません")
    return
