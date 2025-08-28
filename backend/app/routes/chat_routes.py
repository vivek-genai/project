# app/routes/chat.py
from fastapi import APIRouter, Query
from app.services.llm_service import generate_response
from app.services.tts_service import text_to_speech

router = APIRouter()

@router.get("/chat/")
def chat_with_ai(query: str):
    # Get AI response
    ai_text = generate_response(query)

    # Convert response to speech (tts_service handles filename & saving)
    audio_file = text_to_speech(ai_text)

    return {
        "query": query,
        "response": ai_text,
        "audio_file": audio_file
    }
