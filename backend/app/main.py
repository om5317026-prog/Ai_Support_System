from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import ChatRequest, ChatResponse
from app.memory import add_turn, get_history
from app.llm import classify_intent
from app.router import route_and_execute

app = FastAPI(title="AI Customer Support Assistant", version="1.0.0")

# Allow Flutter to call this API (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "running", "model": "llama3"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Step 1 — get conversation history for this session
        history = get_history(request.session_id)

        # Step 2 — classify intent using Ollama
        llm_result = classify_intent(request.message, history)

        # Step 3 — route to tool and build response
        response = route_and_execute(llm_result)

        # Step 4 — save this turn to memory
        add_turn(request.session_id, "user", request.message)
        add_turn(request.session_id, "assistant", response.message)

        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))