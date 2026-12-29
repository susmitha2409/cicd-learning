from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == (
        "Welcome to CI/CD Learning"
    )


def test_add_numbers():
    response = client.get("/add/10/20")

    assert response.status_code == 200
    assert response.json()["result"] == 30


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
