# Assignment 1 — Rule-Based AI Agent

## What it does
A simple conversational agent that uses keyword matching to identify what the user wants and responds accordingly.

## How to run
cd day1
python agent.py

## Example interactions
| You type | Agent does |
|---|---|
| hello | Greets you |
| date | Prints current date and time |
| calculate 10 + 5 | Returns 15 |
| calculate 100 / 4 | Returns 25.0 |
| bye | Exits |

## Architecture
User Input
   ↓
Input Handler   → reads and lowercases input
   ↓
Decision Logic  → keyword matching → intent label
   ↓
Action Executor → runs correct function
   ↓
Output

## Key concepts learned
- Basic agent loop (input → decide → act)
- Rule-based keyword reasoning
- Modular function design