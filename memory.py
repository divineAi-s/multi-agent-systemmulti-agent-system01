from collections import deque
from typing import List, Dict, Any

class ConversationMemory:
    def __init__(self, max_len: int = 20):
        self.buffer = deque(maxlen=max_len)

    def add(self, role: str, content: str):
        self.buffer.append({'role': role, 'content': content})

    def get(self) -> List[Dict[str, str]]:
        return list(self.buffer)

class KnowledgeMemory:
    """A tiny key-value memory store to simulate long-term recall."""
    def __init__(self):
        self.kv: Dict[str, Any] = {}

    def upsert(self, key: str, value: Any):
        self.kv[key.lower()] = value

    def get(self, key: str, default=None):
        return self.kv.get(key.lower(), default)

    def search(self, query: str):
        q = query.lower()
        results = []
        for k, v in self.kv.items():
            if q in k or (isinstance(v, str) and q in v.lower()):
                results.append((k, v))
        return results
