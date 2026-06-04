import os
from dotenv import load_dotenv

load_dotenv()

# ── Groq API ──────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# Best currently supported model on Groq (as of 2026)
# 70B params | 128K context | fast inference | multilingual
DEFAULT_MODEL = "llama-3.3-70b-versatile"

AVAILABLE_MODELS = {
    "llama-3.3-70b-versatile": "Llama 3.3 70B (Best — Recommended)",
    "llama-3.1-8b-instant":    "Llama 3.1 8B  (Fastest — Lightweight)",
    "gemma2-9b-it":            "Gemma 2 9B    (Google — Balanced)",
}

# ── Generation Settings ───────────────────────────────────
DEFAULT_MAX_TOKENS = 1024
DEFAULT_TEMPERATURE = 0.7   # 0.0 = deterministic, 1.0 = creative

# ── Coaching Tone Options ─────────────────────────────────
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
