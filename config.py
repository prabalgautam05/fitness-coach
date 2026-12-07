import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

DEFAULT_MODEL = "qwen/qwen3.8-27b"

AVAILABLE_MODELS = {
    "qwen/qwen3.8-27b": "qwen/qwen3.8-27b (Best — Recommended)",
    "qwen/qwen3.8-27b":    "Llama 3.1 8B  (Fastest — Lightweight)",
    "qwen/qwen3.8-27b":            "Gemma 2 9B    (Google — Balanced)",
}

DEFAULT_MAX_TOKENS = 1024
DEFAULT_TEMPERATURE = 0.7   # 0.0 = deterministic, 1.0 = creative

TONE_OPTIONS = {
    "Strict Coach 💪":       "strict",
    "Friendly Motivator 😊": "friendly",
    "Balanced 🎯":           "balanced",
}

TONE_PROMPTS = {
    "strict": (
        "TONE: You are a strict, no-nonsense coach. Be direct and demanding. "
        "Use tough-love language. Short sentences. No fluff. Push the user hard."
    ),
    "friendly": (
        "TONE: You are a warm, encouraging motivator. Celebrate every small win. "
        "Use emojis occasionally. Be enthusiastic, supportive, and uplifting."
    ),
    "balanced": (
        "TONE: You are a balanced professional coach. Be clear and structured, "
        "firm with guidance but kind and respectful in your delivery."
    ),
}

# ── App Config ────────────────────────────────────────────
APP_TITLE = "FitCoach AI 🏋️"
APP_SUBTITLE = "Your Personal Indian Fitness & Diet Coach"
SYSTEM_PROMPT_PATH = "prompts/system_prompt.txt"
