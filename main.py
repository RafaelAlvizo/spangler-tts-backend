from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import os

from openai_tts import openai_text_to_speech

app = FastAPI(title="Spangler TTS Backend")


class TTSRequest(BaseModel):
    text: str
    voice: Optional[str] = "alloy"


@app.post("/tts")
async def tts(req: TTSRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    try:
        file_path = await openai_text_to_speech(req.text, req.voice or "alloy")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return FileResponse(
        path=file_path,
        media_type="audio/mpeg",
        filename="speech.mp3",
    )
