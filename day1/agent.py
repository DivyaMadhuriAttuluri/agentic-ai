"""
Assignment 1: Rule-Based AI Agent
- Takes user input
- Identifies intent using keyword matching
- Performs action based on intent
"""

import datetime

# ─────────────────────────────────────────
# 1. INPUT HANDLER
# ─────────────────────────────────────────
def get_input():
    return input("You: ").strip().lower()

# ─────────────────────────────────────────
# 2. DECISION LOGIC (keyword matching)
# ─────────────────────────────────────────
def identify_intent(query):
    if "calculate" in query or "+" in query or "-" in query or "*" in query or "/" in query:
        return "calculate"
    elif "date" in query or "today" in query or "time" in query:
        return "date"
    elif "hello" in query or "hi" in query or "hey" in query:
        return "greet"
    elif "bye" in query or "exit" in query or "quit" in query:
        return "exit"
    else:
        return "unknown"

# ─────────────────────────────────────────
# 3. ACTION EXECUTION
# ─────────────────────────────────────────
def execute_action(intent, query):
    if intent == "calculate":
        try:
            # Extract the math expression from query
            expression = query.replace("calculate", "").strip()
            result = eval(expression)
            return f"Result: {result}"
        except Exception:
            return "Sorry, I couldn't calculate that. Try: 'calculate 5 + 3'"

    elif intent == "date":
        now = datetime.datetime.now()
        return f"Current date & time: {now.strftime('%A, %d %B %Y  %I:%M %p')}"

    elif intent == "greet":
        return "Hello! I'm your Rule-Based Agent. Ask me to calculate, get the date, or say bye!"

    elif intent == "exit":
        return "EXIT"

    else:
        return "I didn't understand that. Try: 'hello', 'date', or 'calculate 4 + 5'"

# ─────────────────────────────────────────
# MAIN LOOP
# ─────────────────────────────────────────
def run_agent():
    print("=" * 45)
    print("   Rule-Based AI Agent — Assignment 1")
    print("=" * 45)
    print("Commands: hello | date | calculate 3+4 | bye\n")

    while True:
        query = get_input()
        if not query:
            continue

        intent  = identify_intent(query)
        response = execute_action(intent, query)

        if response == "EXIT":
            print("Agent: Goodbye! 👋")
            break

        print(f"Agent: {response}\n")

if __name__ == "__main__":
    run_agent()