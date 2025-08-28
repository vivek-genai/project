# app/services/conversation_manager.py
from typing import List, Dict
import re


class ConversationManager:
    def __init__(self):
        self.history: List[Dict[str, str]] = []

    def add_message(self, role: str, content: str):
        """Add a message to the conversation history."""
        self.history.append({"role": role, "content": content})  # fixed typo

    def get_history(self) -> List[Dict[str, str]]:
        """Return conversation history."""
        return self.history

    def reset_history(self):
        """Clear all history."""
        self.history = []

    def apply_nudging(self, user_message: str, bot_response: str) -> str:
        """
        If user talks about gold, softly nudge toward digital gold investment.
        """
        if re.search(r"\bgold\b", user_message, re.IGNORECASE):
            nudging_note = (
                "\n\n💡 By the way, if you are interested in gold, "
                "did you know you can start investing in digital gold "
                "easily through our platform?"
            )
            return bot_response + nudging_note
        return bot_response


# Create a single global instance (so all sessions share memory for now)
conversation_manager = ConversationManager()
