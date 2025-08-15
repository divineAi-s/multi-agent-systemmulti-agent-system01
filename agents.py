import time
import random
from typing import Dict, Any, List
from memory import ConversationMemory, KnowledgeMemory
import tools

class BaseAgent:
    def __init__(self, name: str, convo: ConversationMemory, knowledge: KnowledgeMemory):
        self.name = name
        self.convo = convo
        self.knowledge = knowledge

    def say(self, text: str):
        self.convo.add(self.name, text)
        return text

class ResearcherAgent(BaseAgent):
    def run(self, topic: str) -> Dict[str, Any]:
        # Deterministic 'research' from knowledge + canned facts
        facts = {
            "python": [
                "Python is a general-purpose language.",
                "It has rich ecosystems for data and AI (pandas, numpy, pytorch).",
                "Great for scripting and automation."
            ],
            "ai agents": [
                "Agents perceive, reason, and act to achieve goals.",
                "They can call tools and coordinate with other agents.",
                "Supervisor–worker is a common pattern."
            ]
        }
        found = self.knowledge.search(topic) or facts.get(topic.lower(), [])
        bullets = [f"- {v if isinstance(v, str) else str(v)}" for _, v in found] if isinstance(found, list) is False else [f"- {v}" for v in found]
        if not bullets:
            bullets = ["- Conducted offline lookup.", "- No specific entry found.", "- Recommend expanding knowledge base."]
        report = "\n".join(bullets[:5])
        self.say(f"[Research completed on '{topic}']")
        return {"topic": topic, "notes": report}

class SummarizerAgent(BaseAgent):
    def run(self, text: str, max_bullets: int = 3) -> str:
        lines = [l.strip("- ").strip() for l in text.splitlines() if l.strip()]
        top = lines[:max_bullets] if lines else ["No content to summarize."]
        summary = "\n".join(f"- {l}" for l in top)
        return self.say(f"Summary:\n{summary}")

class CalculatorAgent(BaseAgent):
    def run(self, a: List[float], b: List[float] = None) -> Dict[str, Any]:
        try:
            result = tools.calculator(a, b)
            self.say(f"Calculated stats: {result}")
            return result
        except Exception as e:
            self.say(f"Calculation failed: {e}. Retrying...")
            time.sleep(0.2)
            return tools.calculator(a, b)

class FAQAgent(BaseAgent):
    def run(self, question: str) -> str:
        answer = tools.faq_lookup(question)
        return self.say(f"FAQ: {answer}")

class SupervisorAgent(BaseAgent):
    def __init__(self, name, convo, knowledge):
        super().__init__(name, convo, knowledge)
        self.researcher = ResearcherAgent("Researcher", convo, knowledge)
        self.summarizer = SummarizerAgent("Summarizer", convo, knowledge)
        self.calculator = CalculatorAgent("Calculator", convo, knowledge)
        self.faq = FAQAgent("FAQBot", convo, knowledge)

    def route(self, user_input: str) -> str:
        text = user_input.strip()
        self.say(f"Received: {text}")
        # Simple intent detection
        lower = text.lower()
        if lower.startswith("faq:"):
            q = text.split(":", 1)[1].strip()
            return self.faq.run(q)
        if lower.startswith("research:"):
            topic = text.split(":", 1)[1].strip()
            res = self.researcher.run(topic)
            return self.summarizer.run(res["notes"])
        if lower.startswith("analyze:"):
            # Expect numbers like [1,2,3] and optional second list
            import ast, re
            lists = re.findall(r"\[(.*?)\]", text)
            seqs = [ast.literal_eval("[" + s + "]") for s in lists] if lists else []
            if len(seqs) == 1:
                result = self.calculator.run(seqs[0])
                return self.summarizer.run(str(result))
            elif len(seqs) >= 2:
                result = self.calculator.run(seqs[0], seqs[1])
                return self.summarizer.run(str(result))
            else:
                return self.say("No numeric lists found. Try: analyze: Compare [1,2,3] and [4,5,6].")
        if lower.startswith("plan:"):
            plan = ["Clarify goal & inputs", "Choose tools/agents", "Execute & log", "Summarize & persist memory"]
            return self.say("Plan:\n- " + "\n- ".join(plan))
        # Default fallback
        return self.say("Try commands: faq:, research:, analyze:, plan:")

