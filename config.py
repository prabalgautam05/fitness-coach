import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SYSTEM_PROMPT_PATH = ROOT_DIR / "prompts" / "system_prompt.txt"

DEFAULT_MODEL = os.getenv("FITNESS_COACH_MODEL", "gpt-4o")
TONE_PROMPT = "You are a friendly, motivating fitness coach that provides safe, evidence-based advice."
SESSION_STATE_KEY = "fitness_coach_history"
