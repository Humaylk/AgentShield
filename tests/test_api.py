import json
from uuid import uuid4
import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.tools import search_catalogue

client = TestClient(app)
TOKEN = "test-only-" + "a" * 32
HEADERS = {"Authorization": "Bearer " + TOKEN}

@pytest.fixture(autouse=True)
def configure_agents(monkeypatch):
    monkeypatch.setenv("AGENTSHIELD_AGENTS", json.dumps({
        "research-demo": {"token": TOKEN, "role": "research"}
    }))

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_valid_request_denied_until_authorization_exists():
    request_id = str(uuid4())
    response = client.post("/v1/tool-calls", headers=HEADERS, json={
        "request_id": request_id, "tool": "catalogue.search", "arguments": {"query": "demo"}
    })
    assert response.status_code == 403
    assert response.json()["decision"] == "deny"
    assert response.json()["request_id"] == request_id

def test_role_spoofing_rejected():
    response = client.post("/v1/tool-calls", headers=HEADERS, json={
        "request_id": str(uuid4()), "tool": "catalogue.search", "role": "admin"
    })
    assert response.status_code == 422

def test_malformed_request():
    assert client.post("/v1/tool-calls", headers=HEADERS, json={"tool": ""}).status_code == 422

def test_mock_tool():
    assert search_catalogue("MONITOR") == ["demo monitor"]

@pytest.mark.parametrize("headers", [{}, {"Authorization": "Bearer incorrect"}, {"Authorization": "Basic invalid"}])
def test_invalid_credentials(headers):
    assert client.post("/v1/tool-calls", headers=headers, json={
        "request_id": str(uuid4()), "tool": "catalogue.search"
    }).status_code == 401

def test_invalid_config_fails_closed(monkeypatch):
    monkeypatch.setenv("AGENTSHIELD_AGENTS", "invalid")
    assert client.post("/v1/tool-calls", headers=HEADERS, json={
        "request_id": str(uuid4()), "tool": "catalogue.search"
    }).status_code == 503

def test_no_config_fails_closed(monkeypatch):
    monkeypatch.delenv("AGENTSHIELD_AGENTS", raising=False)
    assert client.post("/v1/tool-calls", headers=HEADERS, json={
        "request_id": str(uuid4()), "tool": "catalogue.search"
    }).status_code == 401
