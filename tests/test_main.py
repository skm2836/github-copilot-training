import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_status_endpoint() -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/status")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_log_task_assigns_task_id() -> None:
    payload = {"title": "Test task", "status": "pending", "hours_spent": 3.5}
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post("/log_task", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test task"
    assert data["status"] == "pending"
    assert data["hours_spent"] == 3.5
    assert isinstance(data["task_id"], int)


@pytest.mark.asyncio
async def test_get_task_status() -> None:
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/task/1/status")

    assert response.status_code == 200
    assert response.json() == {"task_id": "1", "status": "complete"}


@pytest.mark.asyncio
async def test_get_task_status_not_found() -> None:
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/task/999/status")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"
