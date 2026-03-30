"""
agent.py  —  Assignment 4: Multi-Step Agent (Planning)
Breaks a task into steps, executes each one, shows intermediate outputs.

Example query:
  "Find the average of 5, 10, 15 and summarize the result"
"""

import re

# ─────────────────────────────────────────
# TOOLS
# ─────────────────────────────────────────
def extract_numbers(text: str) -> list:
    """Step 1 — Extract all numbers from a string."""
    return [float(n) for n in re.findall(r'-?\d+\.?\d*', text)]

def compute_average(numbers: list) -> float:
    """Step 2 — Compute the average of a list of numbers."""
    if not numbers:
        raise ValueError("No numbers to average.")
    return sum(numbers) / len(numbers)

def compute_sum(numbers: list) -> float:
    """Compute the sum."""
    return sum(numbers)

def compute_max(numbers: list) -> float:
    return max(numbers)

def compute_min(numbers: list) -> float:
    return min(numbers)

def generate_summary(numbers: list, operation: str, result: float) -> str:
    """Step 3 — Generate a human-readable summary."""
    nums_str = ", ".join(str(int(n) if n == int(n) else n) for n in numbers)
    return (
        f"You provided the numbers: {nums_str}.\n"
        f"Operation performed: {operation}.\n"
        f"Result: {result:.2f}.\n"
        f"Additional info — Sum: {sum(numbers):.2f}, "
        f"Min: {min(numbers)}, Max: {max(numbers)}, Count: {len(numbers)}."
    )

# ─────────────────────────────────────────
# PLANNER — Decides what steps are needed
# ─────────────────────────────────────────
def plan_steps(query: str) -> list:
    """
    Reads the query and returns an ordered list of step names.
    This is the 'planning' part of a multi-step agent.
    """
    q = query.lower()
    steps = ["extract_numbers"]   # always first

    if "average" in q or "mean" in q:
        steps.append("compute_average")
    elif "sum" in q or "total" in q or "add" in q:
        steps.append("compute_sum")
    elif "max" in q or "maximum" in q or "largest" in q:
        steps.append("compute_max")
    elif "min" in q or "minimum" in q or "smallest" in q:
        steps.append("compute_min")
    else:
        steps.append("compute_average")  # default

    steps.append("generate_summary")     # always last
    return steps

# ─────────────────────────────────────────
# EXECUTOR — Runs each step sequentially
# ─────────────────────────────────────────
def execute_plan(steps: list, query: str) -> str:
    print("\n── Step-by-step execution ──────────────────")
    context = {}   # shared state between steps

    for i, step in enumerate(steps, 1):
        print(f"\nStep {i}: {step}")

        if step == "extract_numbers":
            numbers = extract_numbers(query)
            context["numbers"] = numbers
            print(f"  → Extracted numbers: {numbers}")

        elif step == "compute_average":
            result = compute_average(context["numbers"])
            context["result"] = result
            context["operation"] = "Average"
            print(f"  → Average = {result:.2f}")

        elif step == "compute_sum":
            result = compute_sum(context["numbers"])
            context["result"] = result
            context["operation"] = "Sum"
            print(f"  → Sum = {result:.2f}")

        elif step == "compute_max":
            result = compute_max(context["numbers"])
            context["result"] = result
            context["operation"] = "Maximum"
            print(f"  → Max = {result}")

        elif step == "compute_min":
            result = compute_min(context["numbers"])
            context["result"] = result
            context["operation"] = "Minimum"
            print(f"  → Min = {result}")

        elif step == "generate_summary":
            summary = generate_summary(
                context["numbers"],
                context.get("operation", "Calculation"),
                context.get("result", 0)
            )
            context["summary"] = summary
            print(f"  → Summary generated")

    print("\n── Final Output ────────────────────────────")
    return context.get("summary", "No output generated.")

# ─────────────────────────────────────────
# MAIN AGENT
# ─────────────────────────────────────────
def run_agent():
    print("=" * 55)
    print("   Multi-Step Planning Agent — Assignment 4")
    print("=" * 55)
    print("Examples:")
    print("  Find the average of 5, 10, 15 and summarize")
    print("  What is the sum of 20, 30, 50?")
    print("  Find the maximum of 3, 7, 2, 9, 1")
    print("  bye\n")

    while True:
        query = input("You: ").strip()
        if not query:
            continue
        if query.lower() in ["bye", "exit", "quit"]:
            print("Agent: Goodbye! 👋")
            break

        # ── Plan ──
        steps = plan_steps(query)
        print(f"\n[Plan: {' → '.join(steps)}]")

        # ── Execute ──
        try:
            result = execute_plan(steps, query)
            print(f"\nAgent: {result}\n")
        except Exception as e:
            print(f"Agent: Error during execution — {e}\n")

if __name__ == "__main__":
    run_agent()