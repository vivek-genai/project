from fastapi import APIRouter, UploadFile, File

from app.services.stt_service import transcribe_audio

router = APIRouter(prefix="/stt", tags=["Speech-to-Text"])

@router.post("/transcribe")
async def stt_transcribe(file: UploadFile = File(...)):
    if not file.filename.endswith((".mp3", ".wav", ".m4a", ".mp4", ".mpeg", ".mpga", ".webm")):
        return {"error": "Unsupported file type"}
    text = await transcribe_audio(file)
    return {"transcription": text}
