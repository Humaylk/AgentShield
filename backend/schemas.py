from typing import Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class ToolCall(BaseModel):
    model_config = ConfigDict(extra="forbid")
    request_id: UUID
    tool: str = Field(min_length=1, max_length=100, pattern=r"^[a-z][a-z0-9_.]*$")
    arguments: dict[str, object] = Field(default_factory=dict)

class Decision(BaseModel):
    request_id: UUID
    decision: Literal["deny"]
    reason: str
