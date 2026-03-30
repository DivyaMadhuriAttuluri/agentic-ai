"""
agent.py  —  Assignment 2: Tool-Using Agent
Decides which tool to call based on user input, then runs it.
"""

from tools import calculator, get_weather, summarize_text

# ─────────────────────────────────────────
# TOOL SELECTOR (decision logic)
# ─────────────────────────────────────────
def select_tool(query: str):
    q = query.lower()

    if any(k in q for k in ["calculate", "compute", "+", "-", "*", "/", "math"]):
        return "calculator"
    elif any(k in q for k in ["weather", "temperature", "forecast", "climate"]):
        return "weather"
    elif any(k in q for k in ["summarize", "summary", "summarise", "shorten", "brief"]):
        return "summarizer"
    else:
        return "unknown"

# ─────────────────────────────────────────
# ARGUMENT EXTRACTOR
# ─────────────────────────────────────────
def extract_arg(tool: str, query: str) -> str:
    q = query.lower()

    if tool == "calculator":
        # Remove instruction words, keep the math
        for word in ["calculate", "compute", "what is", "math", "evaluate"]:
            q = q.replace(word, "")
        return q.strip()

    elif tool == "weather":
        for word in ["weather", "temperature", "forecast", "in", "of", "for", "climate", "what is the", "what's the"]:
            q = q.replace(word, "")
        return q.strip()

    elif tool == "summarizer":
        for word in ["summarize", "summary", "summarise", "shorten", "give me a brief of", "brief"]:
            q = q.replace(word, "")
        return q.strip()

    return query

# ─────────────────────────────────────────
# TOOL DISPATCHER
# ─────────────────────────────────────────
def run_tool(tool: str, arg: str) -> str:
    if tool == "calculator":
        return calculator(arg)
    elif tool == "weather":
        return get_weather(arg)
    elif tool == "summarizer":
        return summarize_text(arg)
    else:
        return "❓ I don't know which tool to use. Try: calculate / weather / summarize"

# ─────────────────────────────────────────
# MAIN AGENT LOOP
# ─────────────────────────────────────────
def run_agent():
    print("=" * 50)
    print("   Tool-Using AI Agent — Assignment 2")
    print("=" * 50)
    print("Examples:")
    print("  calculate 45 * 3")
    print("  weather in hyderabad")
    print("  summarize <paste any paragraph>")
    print("  bye\n")

    while True:
        query = input("You: ").strip()
        if not query:
            continue
        if query.lower() in ["bye", "exit", "quit"]:
            print("Agent: Goodbye! 👋")
            break

        tool = select_tool(query)
        arg  = extract_arg(tool, query)
        result = run_tool(tool, arg)

        print(f"[Tool used: {tool}]")
        print(f"Agent: {result}\n")

if __name__ == "__main__":
    run_agent()