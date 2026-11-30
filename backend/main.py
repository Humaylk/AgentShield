from fastapi import FastAPI
from backend.schemas import ToolCall, Decision

app = FastAPI(title="AgentShield", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/tool-calls", response_model=Decision, status_code=403)
def tool_call(request: ToolCall):
    # Fail closed until authentication and authorization are implemented.
    return Decision(request_id=request.request_id, decision="deny",
                    reason="authorization_not_configured")
