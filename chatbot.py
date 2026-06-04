import os
from typing import List, Dict
from config import SYSTEM_PROMPT_PATH, DEFAULT_MODEL, TONE_PROMPT


class FitnessCoachChatbot:
    def __init__(self):
        self.model = DEFAULT_MODEL
        self.system_prompt = self._load_system_prompt()
        self.conversation_history: List[Dict[str, str]] = []

    def _load_system_prompt(self) -> str:
        with open(SYSTEM_PROMPT_PATH, "r", encoding="utf-8") as prompt_file:
            return prompt_file.read()

    def send_message(self, user_message: str) -> str:
        self.conversation_history.append(
            {"role": "user", "content": user_message})
        # Replace this with actual API call integration to your chosen model provider.
        response = self._mock_response(user_message)
        self.conversation_history.append(
            {"role": "assistant", "content": response})
        return response

    def _mock_response(self, user_message: str) -> str:
        return (
            f"Thanks for your question! I would normally query the {self.model} model here using the system prompt. "
            "For now, this is a placeholder response while the chat integration is being wired up."
        )
