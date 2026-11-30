from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_task_lifecycle():
    # 1. Create a task
    create_res = client.post(
        "/tasks", json={"title": "Test CI/CD Pipeline", "completed": False}
    )
    assert create_res.status_code == 201
    created_data = create_res.json()
    task_id = created_data["id"]
    assert created_data["title"] == "Test CI/CD Pipeline"

    # 2. Retrieve tasks
    list_res = client.get("/tasks")
    assert list_res.status_code == 200
    assert any(t["id"] == task_id for t in list_res.json())

    # 3. Update task status
    patch_res = client.patch(f"/tasks/{task_id}", json={"completed": True})
    assert patch_res.status_code == 200
    assert patch_res.json()["completed"] is True

    # 4. Delete task
    del_res = client.delete(f"/tasks/{task_id}")
    assert del_res.status_code == 200
    assert del_res.json() == {"message": "Task deleted"}
