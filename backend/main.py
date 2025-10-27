from fastapi.responses import HTMLResponse
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from .models import Task, TaskIn, TaskPatch
from .storage import load_db, save_db
from .storage import load_db 

app = FastAPI(title="Todo API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)
@app.get("/")
def home():
    return {
        "message": "Todo API is running",
        "try": ["/docs", "/health", "/tasks"]
    }


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tasks", response_model=List[Task])
def list_tasks():
    _, tasks = load_db()
    return tasks

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task_in: TaskIn):
    last_id, tasks = load_db()
    new_id = last_id + 1
    title = task_in.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="Title cannot be empty.")
    task = {"id": new_id, "title": title, "done": False}
    tasks.append(task)
    save_db(new_id, tasks)
    return task

@app.patch("/tasks/{task_id}", response_model=Task)
def patch_task(task_id: int, patch: TaskPatch):
    last_id, tasks = load_db()
    for t in tasks:
        if t["id"] == task_id:
            if patch.title is not None:
                new_title = patch.title.strip()
                if not new_title:
                    raise HTTPException(status_code=400, detail="Title cannot be empty.")
                t["title"] = new_title
            if patch.done is not None:
                t["done"] = bool(patch.done)
            save_db(last_id, tasks)
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    last_id, tasks = load_db()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    save_db(last_id, new_tasks)
    return
@app.get("/")
def home():
    return {
        "message": "Todo API is running",
        "try": ["/docs", "/health", "/tasks"]
    }
@app.get("/web", response_class=HTMLResponse)
def web_list():
    _, tasks = load_db()
    items = "".join(
        f'<li>[{t["id"]:03}] {"✅" if t["done"] else "❌"} {t["title"]}</li>'
        for t in tasks
    )
    return f"""
    <html>
      <head><title>Todo Web View</title></head>
      <body>
        <h1>Todo Tasks</h1>
        <ul>{items or "<li>No tasks yet.</li>"}</ul>
        <p>API docs: <a href="/docs">/docs</a></p>
      </body>
    </html>
    """