import os
import tempfile
from groq import Groq
from fastapi import UploadFile

from app.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)


async def transcribe_audio(file: UploadFile) -> str:
    """
    Transcribe audio using Groq Whisper API
    """
    # Save uploaded file into a temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as temp:
        contents = await file.read()
        temp.write(contents)
        temp_path = temp.name

    # Call Groq Whisper
    with open(temp_path, 'rb') as audio_file:
        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3"
        )

    return transcription.text