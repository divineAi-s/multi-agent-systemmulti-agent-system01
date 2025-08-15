from orchestrator import build_system, pretty_print_convo
from tools import save_report
import sys

BANNER = """
==============================
 Multi‑Agent Chat (Offline)
 Commands:
  - faq: <your question>
  - research: <topic>
  - analyze: Compare [1,2,3] and [4,5,6]
  - plan: <goal>
  - trace: show conversation trace
  - save: save last summary to report.txt
  - exit
==============================
"""

def main():
    sup, convo, knowledge = build_system()
    print(BANNER)
    last_output = None
    while True:
        try:
            user = input("You> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if user.lower() in {"exit", "quit"}:
            print("Bye!")
            break
        if user.lower().startswith("trace"):
            pretty_print_convo(convo)
            continue
        if user.lower().startswith("save"):
            content = convo.get()[-1]['content'] if convo.get() else "No output yet."
            path = save_report(content, "report.txt")
            print(f"Saved report to: {path}")
            continue

        out = sup.route(user)
        if out:
            print(out)
            last_output = out

if __name__ == "__main__":
    main()
