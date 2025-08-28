from gtts import gTTS
import uuid
import os

OUTPUT_DIR = "app/static/audio"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def text_to_speech(text: str, lang: str = "en") -> str:
    """Converts text to speech and saves as an mp3 file."""
    filename = f"{uuid.uuid4()}.mp3"
    filepath = os.path.join(OUTPUT_DIR, filename)

    tts = gTTS(text=text, lang=lang)
    tts.save(filepath)

    return f"/static/audio/{filename}"