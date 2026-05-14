from app.tools.all_tools import TOOL_MAP, UI_TYPE_MAP
from app.models import ChatResponse

def route_and_execute(llm_result: dict) -> ChatResponse:
    """Take LLM result, run the right tool, return structured response."""

    intent = llm_result.get("intent", "unknown")
    filter_val = llm_result.get("filter", "none")
    message = llm_result.get("message", "Here is what I found.")

    context = {}
    if filter_val and filter_val != "none":
        context["filter"] = filter_val

    tool_fn = TOOL_MAP.get(intent)
    ui_type = UI_TYPE_MAP.get(intent, "text_page")

    if tool_fn:
        tool_called = intent + "_tool"
        data = tool_fn(context)
    else:
        tool_called = "none"
        ui_type = "text_page"
        data = None

    return ChatResponse(
        intent=intent,
        tool_called=tool_called,
        ui_type=ui_type,
        message=message,
        data=data
    )