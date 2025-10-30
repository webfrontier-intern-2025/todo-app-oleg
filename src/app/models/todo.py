from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.db.session import Base


class Todo(Base):
    __tablename__ = "todo"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String, nullable=False)
    deadline = Column(DateTime, nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

    completed = Column(Boolean, server_default="0", nullable=False)

    def __repr__(self):
        return (
            f"<Todo id={self.id} completed={self.completed} content={self.content!r}>"
        )
