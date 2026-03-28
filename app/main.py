from fastapi import FastAPI
from .routers.tasks import router as tasks_router
from .core.database import engine
from .models.task import Base

# 创建表（开发用，生产用 Alembic）
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Tracker V0.1")

app.include_router(tasks_router)

@app.get("/")
def root():
    return {"message": "Task Tracker API running - V0.1 个人任务跟踪"}