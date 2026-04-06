"""
tools.py  —  Assignment 2: Tool-Using Agent
Defines 3 independent, reusable tools.
"""
 
import datetime
 
# ─────────────────────────────────────────
# TOOL 1: Calculator
# ─────────────────────────────────────────
def calculator(expression: str) -> str:
    """Evaluates a math expression string and returns the result."""
    try:
        result = eval(expression)
        return f"🧮 Calculator result: {expression} = {result}"
    except Exception as e:
        return f"Calculator error: {e}. Please enter a valid expression like '5 * 3'"
 
# ─────────────────────────────────────────
# TOOL 2: Weather (mocked)
# ─────────────────────────────────────────
MOCK_WEATHER = {
    "hyderabad": {"temp": "34°C", "condition": "Sunny ☀️"},
    "delhi":     {"temp": "28°C", "condition": "Partly Cloudy ⛅"},
    "mumbai":    {"temp": "32°C", "condition": "Humid & Warm 🌫️"},
    "bangalore": {"temp": "24°C", "condition": "Pleasant 🌤️"},
    "chennai":   {"temp": "36°C", "condition": "Hot & Humid 🥵"},
}
 
def get_weather(city: str) -> str:
    """Returns mocked weather data for an Indian city."""
    city = city.strip().lower()
    if city in MOCK_WEATHER:
        info = MOCK_WEATHER[city]
        return f"🌤️ Weather in {city.title()}: {info['temp']}, {info['condition']}"
    else:
        return f"Weather data not available for '{city}'. Try: hyderabad, delhi, mumbai, bangalore, chennai"
 
# ─────────────────────────────────────────
# TOOL 3: Text Summarizer
# ─────────────────────────────────────────
def summarize_text(text: str) -> str:
    """Returns a simple summary: first sentence + word/sentence count."""
    text = text.strip()
 
    # Split into sentences by period
    sentences = [s.strip() for s in text.split('.') if s.strip()]
 
    # Count words correctly — split each sentence into words and count all
    all_words = []
    for sentence in sentences:
        words = sentence.split()
        all_words.extend(words)
    word_count = len(all_words)
 
    if not sentences:
        return "Nothing to summarize."
 
    first = sentences[0]
    return (
        f"📝 Summary:\n"
        f"  First sentence : {first}.\n"
        f"  Total words    : {word_count}\n"
        f"  Total sentences: {len(sentences)}"
    )
 