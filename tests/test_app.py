from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_normalize_endpoint():
    response = client.post("/normalize", json={"values": [0, 5, 10]})
    assert response.status_code == 200
    assert response.json() == {"normalized": [0.0, 0.5, 1.0]}

def test_normalize_rejects_empty_list():
    response = client.post("/normalize", json={"values": []})
    assert response.status_code == 422