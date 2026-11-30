# AgentShield

Open-source security middleware for AI agents.

**Status: early prototype — not production-ready.** Inspired by enterprise AI governance challenges; independent of IBM.

## Architecture
```mermaid
flowchart LR
 A[AI agent] --> G[AgentShield API]
 G --> P[Authentication and policy engine]
 P -->|Allow| T[Registered tools]
 P -->|Deny| D[Blocked]
 P --> L[Redacted audit log]
 L --> U[Monitoring dashboard]
```
Authentication, authorization, dispatch and auditing are planned. The current foundation exposes health and request-validation endpoints only; it never executes tools.

## Local setup (PowerShell)
```powershell
git clone https://github.com/Humaylk/AgentShield.git
cd AgentShield
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. Run tests in another terminal with `.\.venv\Scripts\python.exe -m pytest -q`.

See [architecture](docs/architecture.md) and [sprints](docs/sprints.md). Use synthetic data only.
