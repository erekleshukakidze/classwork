from fastapi import FastAPI
from schemas import Priority, TaskCreateRequest, TaskStatus

app = FastAPI(title="Task Creation API")


@app.get("/tasks/options")
async def get_task_options():
    return {
        "statuses": {name: member.value for name, member in TaskStatus.__members__.items()},
        "priorities": {name: member.value for name, member in Priority.__members__.items()},
    }


@app.post("/tasks")
async def create_task(task: TaskCreateRequest):
    return {
        "message": "Task created successfully",
        "task": task,
    }