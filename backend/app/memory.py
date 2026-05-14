from collections import defaultdict
from typing import List, Dict

_store: Dict[str, List[Dict]] = defaultdict(list)

MAX_TURNS = 5  

def add_turn(session_id: str, role: str, content: str):
    """Add a message to the session history."""
    _store[session_id].append({"role": role, "content": content})
    
    # Trim to last MAX
    if len(_store[session_id]) > MAX_TURNS * 2:
        _store[session_id] = _store[session_id][-(MAX_TURNS * 2):]

def get_history(session_id: str) -> List[Dict]:
    return _store[session_id]

def clear_session(session_id: str):
    _store[session_id] = []