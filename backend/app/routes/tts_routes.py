from fastapi import APIRouter

from app.services.tts_service import text_to_speech

router = APIRouter()

@router.get("/tts/")
async def tts_endpoint(text: str, lang: str = "en"):
    """Generate speech from text."""
    audio_path = text_to_speech(text, lang)
    return {"audio_url": audio_path}
