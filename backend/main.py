from fastapi import FastAPI, Depends
from backend.auth import Agent, authenticate
from backend.schemas import ToolCall, Decision

app = FastAPI(title="AgentShield", version="0.2.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/tool-calls", response_model=Decision, status_code=403)
def tool_call(request: ToolCall, agent: Agent = Depends(authenticate)):
    # Authentication is not authorization. No tools run before AS-07.
    return Decision(request_id=request.request_id, decision="deny",
                    reason="authorization_not_configured")
