from datetime import datetime
from typing import Optional, Sequence
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.todo import Todo


def list_todos(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    completed: Optional[bool] = None,
) -> Sequence[Todo]:
    stmt = select(Todo).offset(skip).limit(limit)
    if completed is not None:
        stmt = stmt.where(Todo.completed == completed)
    return db.execute(stmt).scalars().all()


def get_todo(db: Session, todo_id: int) -> Optional[Todo]:
    stmt = select(Todo).where(Todo.id == todo_id)
    return db.execute(stmt).scalar_one_or_none()


def create_todo(
    db: Session,
    content: str,
    deadline: Optional[datetime] = None,
) -> Todo:
    obj = Todo(content=content, deadline=deadline, completed=False)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_todo(
    db: Session,
    todo_id: int,
    content: Optional[str] = None,
    completed: Optional[bool] = None,
    deadline: Optional[datetime] = None,
) -> Optional[Todo]:
    obj = get_todo(db, todo_id)
    if not obj:
        return None

    if content is not None:
        obj.content = content
    if completed is not None:
        obj.completed = completed
    if deadline is not None:
        obj.deadline = deadline

    db.commit()
    db.refresh(obj)
    return obj


def delete_todo(db: Session, todo_id: int) -> bool:
    obj = get_todo(db, todo_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
