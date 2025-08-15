from typing import Callable, Dict
from memory import ConversationMemory, KnowledgeMemory
from agents import SupervisorAgent

class EventBus:
    def __init__(self):
        self.subs = []

    def subscribe(self, fn: Callable[[dict], None]):
        self.subs.append(fn)

    def publish(self, event: dict):
        for fn in self.subs:
            fn(event)

def build_system():
    convo = ConversationMemory(max_len=100)
    knowledge = KnowledgeMemory()
    # Seed a few knowledge items
    knowledge.upsert("ai agent", "Agents can use tools and act autonomously to reach goals.")
    knowledge.upsert("itops", "IT Operations focuses on reliability, monitoring, and incident response.")
    sup = SupervisorAgent("Supervisor", convo, knowledge)
    return sup, convo, knowledge

def pretty_print_convo(convo):
    print("\n--- Conversation Trace ---")
    for turn in convo.get():
        print(f"[{turn['role']}] {turn['content']}")
    print("--- End Trace ---\n")
