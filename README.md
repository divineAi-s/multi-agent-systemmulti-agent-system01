# Multi‑Agent Chat Simulation (Offline)

A **supervisor–worker** multi‑agent system that runs entirely **offline** (no API keys, no internet).
It demonstrates **agent orchestration**, **tool usage**, **memory**, **goal decomposition**, and **self‑healing retries**.

## 🌟 Features
- **Supervisor Agent** routes tasks and coordinates workers.
- **Workers**: `Researcher`, `Summarizer`, `Calculator`, `FAQBot`.
- **Tool usage & dynamic planning**: Supervisor decomposes goals and calls tools via workers.
- **Memory**: Conversation + knowledge memory (simple vector‑free store).
- **Event bus** (in‑process): Logs agent messages and state transitions.
- **Self‑healing retries**: Workers can fail and retry with backoff.
- **Deterministic offline 'LLM'**: Template‑driven responses for explainability.

## 🗂 Structure
```
multi_agent_chat_sim/
├─ main.py               # CLI entrypoint
├─ orchestrator.py       # Event loop & task graph
├─ agents.py             # Agent classes (Supervisor, Workers)
├─ tools.py              # Simple tools (calc, FAQ, file I/O)
├─ memory.py             # Short-term & long-term memory stores
├─ data/
│  └─ faq.json           # Example domain knowledge
└─ requirements.txt      # (standard library only)
```

## ▶️ How to Run
1. Ensure Python 3.9+
2. Run:
   ```bash
   python main.py
   ```
3. Try prompts like:
   - `analyze: Compare average of [12, 20, 15] against [10, 10, 30] and summarize.`
   - `faq: What is an AI agent?`
   - `research: python basics then summarize in 3 bullets`
   - `plan: create a 3-step plan to debug an offline agent`

## 🧠 What This Demonstrates (for recruiters)
- Supervisor–worker orchestration
- Tool invocation with structured inputs
- Memory persistence across turns
- Goal decomposition into sub‑tasks
- Basic failure handling + retries
- Clear, commented, testable Python

## 📝 Notes
- No external dependencies. Everything runs locally.
- You can extend `tools.py` to integrate real APIs later (Kafka, DBs, etc.).
