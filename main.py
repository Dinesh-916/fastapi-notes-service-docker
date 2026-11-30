import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task & Notes REST API", version="1.0.0")
DB_NAME = "tasks.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed BOOLEAN DEFAULT 0
            )
            """
        )


init_db()


class TaskCreate(BaseModel):
    title: str
    completed: bool = False


class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/tasks")
def get_tasks():
    with get_db_connection() as conn:
        rows = conn.execute("SELECT id, title, completed FROM tasks").fetchall()
    return [
        {
            "id": row["id"],
            "title": row["title"],
            "completed": bool(row["completed"]),
        }
        for row in rows
    ]


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    with get_db_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (title, completed) VALUES (?, ?)",
            (task.title, task.completed),
        )
        task_id = cursor.lastrowid
    return {"id": task_id, "title": task.title, "completed": task.completed}


@app.patch("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    with get_db_connection() as conn:
        existing = conn.execute(
            "SELECT id, title, completed FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
        if not existing:
            raise HTTPException(status_code=404, detail="Task not found")

        new_title = task.title if task.title is not None else existing["title"]
        new_completed = (
            task.completed
            if task.completed is not None
            else bool(existing["completed"])
        )
        conn.execute(
            "UPDATE tasks SET title = ?, completed = ? WHERE id = ?",
            (new_title, new_completed, task_id),
        )
    return {"id": task_id, "title": new_title, "completed": new_completed}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    with get_db_connection() as conn:
        cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}
