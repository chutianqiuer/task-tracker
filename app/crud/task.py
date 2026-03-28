from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from datetime import datetime
from ..models.task import Task, TaskStatus, TaskPriority

def create_task(db: Session, task_data: dict):
    db_task = Task(**task_data)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    due_before: Optional[datetime] = None
) -> List[Task]:
    query = db.query(Task)
    if status:
        query = query.filter(Task.status == status)
    if priority:
        query = query.filter(Task.priority == priority)
    if due_before:
        query = query.filter(Task.due_date < due_before)
    return query.offset(skip).limit(limit).all()

def get_task(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()

def update_task(db: Session, task_id: int, task_data: dict):
    task = get_task(db, task_id)
    if not task:
        return None
    for key, value in task_data.items():
        if value is not None:
            setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task_id: int):
    task = get_task(db, task_id)
    if not task:
        return False
    db.delete(task)
    db.commit()
    return True

def get_board(db: Session):
    """看板视图：按状态分组"""
    return {
        "todo": get_tasks(db, status=TaskStatus.todo),
        "doing": get_tasks(db, status=TaskStatus.doing),
        "done": get_tasks(db, status=TaskStatus.done),
        "cancelled": get_tasks(db, status=TaskStatus.cancelled),
    }