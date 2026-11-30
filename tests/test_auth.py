import json
import pytest
from fastapi.security import HTTPAuthorizationCredentials
from backend.auth import authenticate

@pytest.mark.parametrize("role", ["research", "operator"])
def test_role_derived_from_server(monkeypatch, role):
    token = "test-only-" + "b" * 32
    monkeypatch.setenv("AGENTSHIELD_AGENTS", json.dumps({"agent-one": {"token": token, "role": role}}))
    agent = authenticate(HTTPAuthorizationCredentials(scheme="Bearer", credentials=token))
    assert agent.agent_id == "agent-one"
    assert agent.role == role
