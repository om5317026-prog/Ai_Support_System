from pydantic import BaseModel
from typing import Any, Optional

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"

class ChatResponse(BaseModel):
    intent: str
    tool_called: str
    ui_type: str
    message: str
    data: Optional[dict[str, Any]] = None