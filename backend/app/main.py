from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.routes import stt_routes, tts_routes, chat_routes

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

@app.get('/health')
def health():
    return {"status": "ok", "service": "voice-bot-api"}

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")


# Include routers
app.include_router(stt_routes.router)
app.include_router(tts_routes.router)
app.include_router(chat_routes.router)