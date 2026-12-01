
import pytest
from fastapi.testclient import TestClient

from main import NOTES, app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_notes():
    NOTES.clear()


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello from devpilot-demo"}


def test_create_note():
    response = client.post("/api/notes", json={"title": "Hi", "body": "There"})
    assert response.status_code == 200
    assert response.json() == {"title": "Hi", "body": "There"}


def test_list_notes_empty():
    assert client.get("/api/notes").json() == []