from fastapi import FastAPI
from .routers.tasks import router as tasks_router
from .core.database import engine
from .models.task import Base

# 开发临时创建表，生产必须用 Alembic！
# Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Tracker",
    version="0.1.0",
    description="极简个人任务跟踪 - V0.1 MVP"
)

app.include_router(tasks_router, prefix="/api/v1")

@app.get("/")
def root():
    return {
        "message": "Task Tracker API 运行中",
        "version": "V0.1",
        "docs": "/docs",
        "board": "/api/v1/tasks/board"
    }