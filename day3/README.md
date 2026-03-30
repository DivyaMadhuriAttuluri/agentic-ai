# Assignment 3 — LLM-Based Agent

## What it does
Uses an **LLM (Claude)** to decide which tool to call instead of keyword matching.  
Falls back to a simulated LLM decision if no API key is available — **still fully demonstrable**.

## How to run

### Without API key (simulation mode — works for evaluation)
```bash
cd day3
python agent.py
# Press Enter when asked for API key
```

### With real Anthropic API key
```bash
cd day3
export ANTHROPIC_API_KEY=sk-ant-...
python agent.py
```

### Install dependency (only needed for real API)
```bash
pip install anthropic
```

## Features
- LLM selects tool by returning structured JSON
- All interactions logged to `agent_log.txt`
- Graceful fallback if API unavailable

## Log format (agent_log.txt)
```json
{
  "timestamp": "2025-08-01T10:30:00",
  "input": "calculate 45 * 3",
  "llm_decision": {"tool": "calculator", "argument": "45 * 3"},
  "output": "Calculator: 45 * 3 = 135"
}
```

## Key concepts learned
- Prompt-based decision making
- LLM integration with tool selection
- Structured JSON output from LLM
- Interaction logging