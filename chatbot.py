from groq import Groq
from config import GROQ_API_KEY, DEFAULT_MAX_TOKENS, SYSTEM_PROMPT_PATH, TONE_PROMPTS
import os


def load_system_prompt() -> str:
    """Load the base system prompt from file."""
    path = SYSTEM_PROMPT_PATH
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    return "You are FitCoach AI, a helpful fitness and diet coach specializing in Indian food and culture."


def build_full_system_prompt(tone: str, user_profile_summary: str = "") -> str:
    """
    Combines base system prompt + tone instruction + user profile.
    """
    base_prompt = load_system_prompt()
    tone_prompt = TONE_PROMPTS.get(tone, TONE_PROMPTS["balanced"])
    profile_section = f"\n\n{user_profile_summary}" if user_profile_summary.strip(
    ) else ""

    return f"{base_prompt}\n\n{tone_prompt}{profile_section}"


class FitCoachBot:
    """
    Core chatbot class.
    Manages conversation history and Groq API calls.
    """

    def __init__(self, model: str, tone: str = "balanced"):
        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found. Please set it in your .env file.")

        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = model
        self.tone = tone
        self.history: list[dict] = []   # stores user + assistant turns only

    def reset(self):
        """Clear conversation history."""
        self.history = []

    def update_settings(self, model: str = None, tone: str = None):
        """Update model or tone mid-session."""
        if model:
            self.model = model
        if tone:
            self.tone = tone

    def chat(
        self,
        user_message: str,
        user_profile_summary: str = "",
        max_tokens: int = DEFAULT_MAX_TOKENS,
        temperature: float = 0.7,
        stream: bool = True,
    ):
        """
        Send a message and get a response.

        If stream=True  → returns a generator (for Streamlit st.write_stream)
        If stream=False → returns a plain string
        """
        # Build system prompt fresh each call (tone/profile may change)
        system_prompt = build_full_system_prompt(
            self.tone, user_profile_summary)

        # Append user message to history
        self.history.append({"role": "user", "content": user_message})

        # Full messages payload = system + full history
        messages = [
            {"role": "system", "content": system_prompt}] + self.history

        if stream:
            return self._stream_response(messages, max_tokens, temperature)
        else:
            return self._full_response(messages, max_tokens, temperature)

    def _stream_response(self, messages, max_tokens, temperature):
        """Generator that yields text chunks for streaming."""
        response_stream = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=True,
        )

        full_response = ""
        for chunk in response_stream:
            delta = chunk.choices[0].delta.content
            if delta:
                full_response += delta
                yield delta

        # After streaming, append full assistant response to history
        self.history.append({"role": "assistant", "content": full_response})

    def _full_response(self, messages, max_tokens, temperature) -> str:
        """Returns a complete response string (non-streaming)."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=False,
        )
        assistant_message = response.choices[0].message.content

        # Append to history
        self.history.append(
            {"role": "assistant", "content": assistant_message})
        return assistant_message

    def get_history(self) -> list[dict]:
        return self.history

    def get_history_for_export(self) -> list[dict]:
        return self.history.copy()
