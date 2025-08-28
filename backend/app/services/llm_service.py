# app/services/llm_service.py
from groq import Groq
from app.config import settings
from app.services.conversation_manager import conversation_manager

client = Groq(api_key=settings.GROQ_API_KEY)


def generate_response(prompt: str) -> str:
    """
    Queries Groq Llama3 model with conversation history and returns response.
    Applies nudging if relevant.
    """
    # Add user message
    conversation_manager.add_message("user", prompt)

    # Build messages with history
    messages = [{"role": "system", "content": "You are a helpful professional financial assistant."}]
    messages.extend(conversation_manager.get_history())

    chat_completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=messages,
        temperature=0.7,
        max_tokens=256,
    )

    ai_text = chat_completion.choices[0].message.content

    # Apply nudging logic
    final_text = conversation_manager.apply_nudging(prompt, ai_text)

    # Save assistant reply
    conversation_manager.add_message("assistant", final_text)

    return final_text
