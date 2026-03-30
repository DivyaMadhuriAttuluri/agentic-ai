"""
agent.py  —  Assignment 3: LLM-Based Agent
Uses Claude (Anthropic API) to decide which tool to call.
Logs every interaction to agent_log.txt
"""

import json
import datetime
import sys
import os

# ── Try to import anthropic ──────────────────────────────────────────────────
try:
    import anthropic
    HAS_API = True
except ImportError:
    HAS_API = False

# ─────────────────────────────────────────
# TOOLS  (same as Assignment 2)
# ─────────────────────────────────────────
def calculator(expression: str) -> str:
    try:
        result = eval(expression)
        return f"Calculator: {expression} = {result}"
    except Exception as e:
        return f"Calculator error: {e}"

MOCK_WEATHER = {
    "hyderabad": "34°C, Sunny ☀️",
    "delhi":     "28°C, Partly Cloudy ⛅",
    "mumbai":    "32°C, Humid 🌫️",
    "bangalore": "24°C, Pleasant 🌤️",
}

def get_weather(city: str) -> str:
    city = city.strip().lower()
    return f"Weather in {city.title()}: {MOCK_WEATHER.get(city, 'City not found')}"

def summarize_text(text: str) -> str:
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    words = len(text.split())
    first = sentences[0] if sentences else ""
    return f"Summary — First sentence: '{first}'. Words: {words}, Sentences: {len(sentences)}."

TOOLS = {
    "calculator": calculator,
    "weather":    get_weather,
    "summarizer": summarize_text,
}

# ─────────────────────────────────────────
# LOGGER
# ─────────────────────────────────────────
LOG_FILE = "agent_log.txt"

def log(entry: dict):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

# ─────────────────────────────────────────
# LLM DECISION (real API)
# ─────────────────────────────────────────
SYSTEM_PROMPT = """You are a tool-selection assistant.
Given a user query, respond ONLY with a JSON object (no markdown, no extra text):
{
  "tool": "<calculator | weather | summarizer | none>",
  "argument": "<the relevant argument to pass to the tool>"
}

Rules:
- calculator  → math expressions (e.g., "45 * 3")
- weather     → city name only (e.g., "hyderabad")
- summarizer  → the text to summarize
- none        → for greetings or unrelated queries; set argument to ""
"""

def llm_select_tool(query: str, api_key: str) -> dict:
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=200,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": query}],
    )
    raw = message.content[0].text.strip()
    return json.loads(raw)

# ─────────────────────────────────────────
# SIMULATED LLM DECISION (fallback — no API)
# ─────────────────────────────────────────
def simulated_llm_select_tool(query: str) -> dict:
    """Mimics what an LLM would return — for demo without API key."""
    q = query.lower()
    if any(c in q for c in ["+", "-", "*", "/", "calculate", "compute"]):
        expr = query.lower()
        for w in ["calculate", "compute", "what is"]:
            expr = expr.replace(w, "")
        return {"tool": "calculator", "argument": expr.strip()}
    elif "weather" in q or "temperature" in q:
        city = q.replace("weather", "").replace("in", "").replace("temperature", "").strip()
        return {"tool": "weather", "argument": city}
    elif "summarize" in q or "summary" in q:
        arg = q.replace("summarize", "").replace("summary", "").strip()
        return {"tool": "summarizer", "argument": arg}
    else:
        return {"tool": "none", "argument": ""}

# ─────────────────────────────────────────
# MAIN AGENT
# ─────────────────────────────────────────
def run_agent():
    print("=" * 55)
    print("   LLM-Based AI Agent — Assignment 3")
    print("=" * 55)

    # Ask for API key (optional)
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key and HAS_API:
        api_key = input("Enter your Anthropic API key (or press Enter to use simulation): ").strip()

    use_real_llm = HAS_API and bool(api_key)
    mode = "🤖 Real LLM (Claude)" if use_real_llm else "🔄 Simulated LLM (no API key)"
    print(f"Mode: {mode}")
    print(f"Logs: {LOG_FILE}\n")

    print("Examples:")
    print("  calculate 99 / 3")
    print("  weather in mumbai")
    print("  summarize <any paragraph>")
    print("  bye\n")

    while True:
        query = input("You: ").strip()
        if not query:
            continue
        if query.lower() in ["bye", "exit", "quit"]:
            print("Agent: Goodbye! 👋")
            break

        # ── LLM decides ──
        try:
            if use_real_llm:
                decision = llm_select_tool(query, api_key)
            else:
                decision = simulated_llm_select_tool(query)
        except Exception as e:
            print(f"[LLM error: {e}] Falling back to simulation.")
            decision = simulated_llm_select_tool(query)

        tool_name = decision.get("tool", "none")
        argument  = decision.get("argument", query)

        # ── Execute tool ──
        if tool_name in TOOLS:
            output = TOOLS[tool_name](argument)
        else:
            output = f"I'm not sure how to help with: '{query}'"

        # ── Log entry ──
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "input": query,
            "llm_decision": decision,
            "output": output,
        }
        log(entry)

        print(f"[LLM selected tool: {tool_name}]")
        print(f"Agent: {output}\n")

if __name__ == "__main__":
    run_agent()