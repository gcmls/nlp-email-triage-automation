import pytest
from fastapi.testclient import TestClient
from api.main import app, load_model

# ensure model is loaded for tests
load_model()
client = TestClient(app)

def test_health():
    assert client.get('/health').status_code == 200

def test_triage():
    payload = {"subject": "Invoice question INV-1234", "body": "question about payment", "sender": "a@b.com"}
    r = client.post("/triage", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "intent" in data and data["intent"] in {"billing","support","sales"}
