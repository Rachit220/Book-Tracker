from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_add_book():
    r = client.post("/books", json={
        "title": "1984",
        "author": "Orwell",
        "status": "planned"
    })
    assert r.status_code == 201

def test_list_books():
    r = client.get("/books")
    assert r.status_code == 200
