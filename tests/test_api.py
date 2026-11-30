from uuid import uuid4
from fastapi.testclient import TestClient
from backend.main import app
from backend.tools import search_catalogue

client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_valid_request_denied_until_authorization_exists():
    request_id = str(uuid4())
    response = client.post("/v1/tool-calls", json={
        "request_id": request_id, "tool": "catalogue.search", "arguments": {"query": "demo"}
    })
    assert response.status_code == 403
    assert response.json()["decision"] == "deny"
    assert response.json()["request_id"] == request_id

def test_role_spoofing_rejected():
    response = client.post("/v1/tool-calls", json={
        "request_id": str(uuid4()), "tool": "catalogue.search", "role": "admin"
    })
    assert response.status_code == 422

def test_malformed_request():
    assert client.post("/v1/tool-calls", json={"tool": ""}).status_code == 422

def test_mock_tool():
    assert search_catalogue("MONITOR") == ["demo monitor"]
