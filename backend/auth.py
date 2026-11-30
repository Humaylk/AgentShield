"""Development credential authentication; no credentials are committed."""
import hashlib
import hmac
import json
import os
from dataclasses import dataclass
from fastapi import HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

bearer = HTTPBearer(auto_error=False)
ROLES = {"research", "operator"}

@dataclass(frozen=True)
class Agent:
    agent_id: str
    role: str

def load_agents():
    raw = json.loads(os.environ.get("AGENTSHIELD_AGENTS", "{}"))
    if not isinstance(raw, dict):
        raise ValueError("Invalid agent configuration")
    agents = []
    seen = set()
    for agent_id, record in raw.items():
        if not isinstance(agent_id, str) or not agent_id or not isinstance(record, dict):
            raise ValueError("Invalid agent configuration")
        token = record.get("token")
        role = record.get("role")
        if not isinstance(token, str) or len(token) < 32 or role not in ROLES:
            raise ValueError("Invalid agent credentials or role")
        digest = hashlib.sha256(token.encode()).digest()
        if digest in seen:
            raise ValueError("Duplicate credentials")
        seen.add(digest)
        agents.append((digest, Agent(agent_id, role)))
    return agents

def authenticate(credentials: HTTPAuthorizationCredentials | None = Security(bearer)) -> Agent:
    try:
        agents = load_agents()
    except (ValueError, TypeError):
        raise HTTPException(status_code=503, detail="Authentication unavailable")
    if credentials is not None:
        digest = hashlib.sha256(credentials.credentials.encode()).digest()
        for expected, agent in agents:
            if hmac.compare_digest(expected, digest):
                return agent
    raise HTTPException(status_code=401, detail="Invalid or missing credentials",
                        headers={"WWW-Authenticate": "Bearer"})
