# Assignment 2 — Tool-Using Agent

## What it does
Agent that selects the right tool based on your query and calls it.

## How to run
cd day2
python agent.py

## Tools available
| Tool | Trigger words | Example |
|---|---|---|
| Calculator | calculate, compute, +, -, *, / | calculate 45 * 3 |
| Weather | weather, temperature, forecast | weather in hyderabad |
| Summarizer | summarize, summary, brief | summarize The sky is blue. Clouds form water vapor. |

## File structure
day2/
├── tools.py   - 3 tool functions (calculator, weather, summarizer)
├── agent.py   - decides which tool to use and calls it
└── README.md

## Key concepts learned
- Tool abstraction (each tool is a separate function)
- Tool selection via keyword matching
- Argument extraction and passing
- Modular programming