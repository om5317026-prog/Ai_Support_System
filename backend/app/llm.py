import httpx
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:1b"

def build_prompt(message: str, history: list) -> str:
    """Build the classification prompt with conversation history."""

    
    history_text = ""
    if history:
        history_text = "Recent conversation:\n"
        for turn in history[-6:]:
            history_text += f"{turn['role'].upper()}: {turn['content']}\n"
        history_text += "\n"

    return f"""You are an AI customer support intent classifier.

{history_text}User message: "{message}"

Classify the user's intent into EXACTLY one of these:
- order_tracking: user wants to track an order or package
- refund_request: user wants a refund or return
- complaint: user is complaining about something
- escalation: user wants to speak to a manager
- hotel_search: user wants to find or book hotels
- flight_search: user wants to find or book flights
- unknown: none of the above

Also detect if the user is refining a previous result (e.g. "cheaper ones", "better rated").

Respond ONLY with valid JSON. No explanation. No markdown. Just this exact format:
{{
  "intent": "<intent here>",
  "confidence": <0.0 to 1.0>,
  "filter": "<cheaper|higher_rated|none>",
  "message": "<short friendly response to the user>"
}}"""


def classify_intent(message: str, history: list) -> dict:
    """Send message to Ollama and get intent classification."""

    prompt = build_prompt(message, history)

    try:
        response = httpx.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.1,  # low = more deterministic
                    "top_p": 0.9
                }
            },
            timeout=60.0
        )
        response.raise_for_status()
        raw = response.json()["response"].strip()

        match = re.search(r'\{.*\}', raw, re.DOTALL)
        if match:
            return json.loads(match.group())

        return _fallback()

    except Exception as e:
        print(f"[LLM ERROR] {e}")
        return _fallback()


def _fallback() -> dict:
    """Safe default if LLM fails."""
    return {
        "intent": "unknown",
        "confidence": 0.0,
        "filter": "none",
        "message": "I'm sorry, I didn't understand that. Could you rephrase?"
    }