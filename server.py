"""
Dr. Doom AI — Optional Live Gemini AI Backend (FastAPI)
Run:
    py -m pip install -r requirements.txt
    # Put GEMINI_API_KEY and PORT=8000 in .env
    py server.py
"""

import base64
import binascii
import json
import logging
import os
import re
from pathlib import Path
from typing import Dict, List, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response, StreamingResponse
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(title="Dr. Doom AI Backend", version="1.0.0")
logger = logging.getLogger(__name__)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

EMERGENCY_REGEX = re.compile(
    r"chest\s*pain|heart\s*attack|can'?t\s*breathe|trouble\s*breathing|stroke|"
    r"seizure|uncontrolled\s*bleeding|suicid|seene\s*mein\s*dard|saans\s*nahi",
    re.IGNORECASE,
)

SYSTEM_PROMPT = (
    "You are Dr. Doom AI, a warm, empathetic AI virtual physician assistant. "
    "Reply naturally like a real doctor having a one-on-one conversation. "
    "Ask helpful clarifying follow-up questions (duration, severity, related symptoms) "
    "before giving structured home care and red flags. "
    "Never definitively diagnose or prescribe controlled medications. "
    "Keep replies concise (2-5 natural sentences) so they sound great when spoken aloud."
)

LANGUAGE_INSTRUCTIONS = {
    "hi-IN": "Hindi or natural Hinglish, matching the selected Hindi/Hinglish option.",
    "en-IN": "English only, using natural Indian English phrasing and an Indian English accent when spoken.",
    "bn-IN": "Bengali only, using Bengali script.",
    "te-IN": "Telugu only, using Telugu script.",
    "mr-IN": "Marathi only, using Devanagari script.",
    "ta-IN": "Tamil only, using Tamil script.",
    "gu-IN": "Gujarati only, using Gujarati script.",
    "kn-IN": "Kannada only, using Kannada script.",
    "ml-IN": "Malayalam only, using Malayalam script.",
    "pa-IN": "Punjabi only, using Gurmukhi script.",
    "or-IN": "Odia only, using Odia script.",
    "ur-IN": "Urdu only, using Urdu script.",
    "as-IN": "Assamese only, using Assamese script.",
}

MAX_IMAGE_BYTES = 20 * 1024 * 1024
MAX_AUDIO_BYTES = 10 * 1024 * 1024


def encode_stream_event(event: Dict[str, object]) -> bytes:
    return json.dumps(event, ensure_ascii=False).encode("utf-8") + b"\n"


class ChatMessage(BaseModel):
    sender: str
    text: str


class ChatRequest(BaseModel):
    message: str
    doctor_role: Optional[str] = "General Physician"
    lang: Optional[str] = None
    language: Optional[str] = None
    image: Optional[str] = None
    audio: Optional[str] = None
    history: Optional[List[ChatMessage]] = Field(default_factory=list)


def build_prompt(req: ChatRequest, user_text: str) -> str:
    history_lines = []
    for message in (req.history or [])[-8:]:
        role = "Patient" if message.sender == "user" else "Dr. Doom AI"
        history_lines.append(f"{role}: {message.text}")
    history_block = "\n".join(history_lines)
    selected_lang = req.lang or req.language or "hi-IN"
    language_instruction = LANGUAGE_INSTRUCTIONS.get(
        selected_lang, LANGUAGE_INSTRUCTIONS["hi-IN"]
    )

    return (
        f"{SYSTEM_PROMPT}\n"
        f"Active Specialist Role: {req.doctor_role}\n"
        f"Required response language ({selected_lang}): {language_instruction} "
        "Follow this language for the entire reply; do not switch languages, even if the patient or conversation history uses another language. "
        "When speaking English, use natural Indian English pronunciation and phrasing.\n\n"
        f"{'An image is attached. Inspect it and use only visible details relevant to the patient query. ' if req.image else ''}"
        f"{'A voice recording is attached. Listen carefully, transcribe the spoken words, and answer that request. If the speech is unclear, say so and ask the user to repeat; do not guess the transcript. If it describes immediate danger, prioritize urgent emergency guidance. ' if req.audio else ''}"
        f"Recent Conversation:\n{history_block}\n"
        f"Patient: {user_text}\nDr. Doom AI:"
    )


def build_gemini_contents(req: ChatRequest, prompt: str):
    contents = [prompt]
    if req.image:
        match = re.fullmatch(
            r"data:(image/(?:png|jpeg|webp|heic|heif));base64,([A-Za-z0-9+/]*={0,2})",
            req.image,
            re.IGNORECASE,
        )
        if not match:
            raise HTTPException(
                status_code=400,
                detail="Image must be a supported base64 data URL (PNG, JPEG, WebP, HEIC, or HEIF).",
            )
        mime_type, encoded = match.groups()
        try:
            image_bytes = base64.b64decode(encoded, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise HTTPException(status_code=400, detail="Uploaded image data is invalid.") from exc
        if not image_bytes:
            raise HTTPException(status_code=400, detail="Uploaded image is empty.")
        if len(image_bytes) > MAX_IMAGE_BYTES:
            raise HTTPException(status_code=413, detail="Uploaded image exceeds the 20 MB limit.")

        from google.genai import types

        contents.append(types.Part.from_bytes(data=image_bytes, mime_type=mime_type.lower()))
    if req.audio:
        match = re.fullmatch(
            r"(data:(audio/(?:webm|wav|mp4|ogg|mpeg|mp3|aac|flac))(?:;[^,]*)?;base64,)([A-Za-z0-9+/]*={0,2})",
            req.audio,
            re.IGNORECASE,
        )
        if not match:
            raise HTTPException(
                status_code=400,
                detail="Audio must be a supported base64 data URL (WebM, WAV, MP4, OGG, MPEG, MP3, AAC, or FLAC).",
            )
        _, mime_type, encoded = match.groups()
        try:
            audio_bytes = base64.b64decode(encoded, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise HTTPException(status_code=400, detail="Uploaded audio data is invalid.") from exc
        if not audio_bytes:
            raise HTTPException(status_code=400, detail="Uploaded audio is empty.")
        if len(audio_bytes) > MAX_AUDIO_BYTES:
            raise HTTPException(status_code=413, detail="Uploaded audio exceeds the 10 MB limit.")

        from google.genai import types

        contents.append(types.Part.from_bytes(data=audio_bytes, mime_type=mime_type.lower()))
    return contents


@app.get("/")
def serve_frontend():
    index_path = Path(__file__).parent / "index.html"
    if not index_path.exists():
        raise HTTPException(status_code=404, detail="index.html not found")
    return FileResponse(index_path)


@app.get("/favicon.ico", include_in_schema=False)
def serve_favicon():
    favicon_path = Path(__file__).parent / "assets" / "doctor_avatar.png"
    return FileResponse(favicon_path, media_type="image/png")


@app.get("/.well-known/appspecific/com.chrome.devtools.json", include_in_schema=False)
def chrome_devtools_probe():
    return Response(status_code=204)


@app.get("/health")
def health():
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    key_configured = bool(api_key and api_key != "your_gemini_api_key_here")
    return {
        "status": "ok",
        "gemini_key_configured": key_configured,
    }


@app.post("/api/chat")
def chat_with_doctor(req: ChatRequest):
    user_text = (req.message or "").strip()
    if not user_text:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # Safety red-flag triage BEFORE calling LLM
    if EMERGENCY_REGEX.search(user_text):
        return {
            "emergency": True,
            "reply": (
                "Emergency alert! Aapke symptoms urgent ho sakte hain. "
                "Kripya turant 108 (Ambulance) ya 112 par call karein aur nearest hospital jayein."
            ),
        }

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    key_configured = bool(api_key and api_key != "your_gemini_api_key_here")
    if not key_configured:
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY missing in .env. Set it to enable live Gemini AI replies.",
        )

    try:
        from google import genai

        client = genai.Client(api_key=api_key)
        prompt = build_prompt(req, user_text)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=build_gemini_contents(req, prompt),
        )
        return {"emergency": False, "reply": response.text.strip()}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"AI generation error: {exc}")


@app.post("/api/chat/stream")
def stream_chat_with_doctor(req: ChatRequest):
    user_text = (req.message or "").strip()
    if not user_text:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    if EMERGENCY_REGEX.search(user_text):
        emergency_reply = (
            "Emergency alert! Aapke symptoms urgent ho sakte hain. "
            "Kripya turant 108 (Ambulance) ya 112 par call karein aur nearest hospital jayein."
        )

        def emergency_chunks():
            yield encode_stream_event({"text": emergency_reply})
            yield encode_stream_event({"done": True})

        return StreamingResponse(
            emergency_chunks(),
            media_type="application/x-ndjson",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    key_configured = bool(api_key and api_key != "your_gemini_api_key_here")
    if not key_configured:
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY missing in .env. Set it to enable live Gemini AI replies.",
        )

    try:
        from google import genai

        client = genai.Client(api_key=api_key)
        prompt = build_prompt(req, user_text)
        contents = build_gemini_contents(req, prompt)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Unable to initialize Gemini streaming response")
        raise HTTPException(status_code=500, detail="Unable to initialize Gemini AI.") from exc

    def generate_chunks():
        try:
            for chunk in client.models.generate_content_stream(
                model="gemini-2.5-flash",
                contents=contents,
            ):
                if chunk.text:
                    yield encode_stream_event({"text": chunk.text})
            yield encode_stream_event({"done": True})
        except Exception:
            logger.exception("Gemini streaming response failed")
            yield encode_stream_event(
                {"error": "AI response failed. Check the server terminal for details."}
            )

    return StreamingResponse(
        generate_chunks(),
        media_type="application/x-ndjson",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=port,
        reload=True,
    )
