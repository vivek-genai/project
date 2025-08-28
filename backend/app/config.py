import os
from dotenv import load_dotenv

# Load .env file content
load_dotenv()

class Settings:
    PROJECT_NAME: str = "Voice Bot API"
    VERSION: str = "0.1.0"

    # External API Keys
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

settings = Settings()