# fastapi-notes-service-docker
# FastAPI Task Manager (Dockerized REST API + CI/CD)

A lightweight CRUD REST API built with **FastAPI** and **SQLite**, featuring automated **Pytest** integration tests, a **GitHub Actions** CI pipeline, and **Docker** containerization.

## Tech Stack
- **Backend:** Python 3.11, FastAPI, Pydantic, Uvicorn
- **Database:** SQLite
- **Testing & CI/CD:** Pytest, GitHub Actions
- **Containerization:** Docker

## API Endpoints
- `GET /health` – Service health check
- `GET /tasks` – Retrieve all tasks
- `POST /tasks` – Create a new task
- `PATCH /tasks/{task_id}` – Update task title or completion status
- `DELETE /tasks/{task_id}` – Delete a task by ID

## Local Setup & Testing
```bash
# Install dependencies
pip install -r requirements.txt

# Run automated tests
pytest -v

# Start the API server
uvicorn main:app --reload
```
Open `http://127.0.0` to test endpoints interactively via Swagger UI.

## Run with Docker
```bash
docker build -t fastapi-task-manager .
docker run -d -p 8000:8000 fastapi-task-manager
```
