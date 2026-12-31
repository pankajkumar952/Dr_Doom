import asyncio
import base64
import json
import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from fastapi import HTTPException
from fastapi.testclient import TestClient
from server import (
    ChatRequest,
    app,
    build_gemini_contents,
    build_prompt,
    stream_chat_with_doctor,
)


class ServerTests(unittest.TestCase):
    @staticmethod
    def collect_body(response):
        async def collect():
            return [chunk async for chunk in response.body_iterator]

        return asyncio.run(collect())

    def test_gemini_stream_yields_utf8_bytes(self):
        audio_bytes = b"sample audio"
        request = ChatRequest(
            message="Voice message",
            lang="hi-IN",
            audio=f"data:audio/webm;codecs=opus;base64,{base64.b64encode(audio_bytes).decode()}",
        )
        with patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}):
            with patch("google.genai.Client") as client_class:
                client = client_class.return_value
                client.models.generate_content_stream.return_value = [
                    SimpleNamespace(text="नमस्ते"),
                ]
                response = stream_chat_with_doctor(request)

        chunks = self.collect_body(response)
        self.assertTrue(all(isinstance(chunk, bytes) for chunk in chunks))
        events = [json.loads(chunk) for chunk in chunks]
        self.assertEqual(events[0], {"text": "नमस्ते"})
        self.assertEqual(events[-1], {"done": True})
        contents = client.models.generate_content_stream.call_args.kwargs["contents"]
        self.assertEqual(contents[1].inline_data.data, audio_bytes)

    def test_emergency_stream_yields_utf8_bytes(self):
        response = stream_chat_with_doctor(ChatRequest(message="chest pain"))
        chunks = self.collect_body(response)

        self.assertTrue(all(isinstance(chunk, bytes) for chunk in chunks))
        self.assertEqual(json.loads(chunks[-1]), {"done": True})

    def test_selected_lang_is_injected_into_prompt(self):
        language_samples = {
            "ta-IN": "Tamil only",
            "ur-IN": "Urdu only",
            "as-IN": "Assamese only",
        }
        for language, instruction in language_samples.items():
            with self.subTest(language=language):
                prompt = build_prompt(
                    ChatRequest(message="recognized words", lang=language),
                    "recognized words",
                )
                self.assertIn(
                    f"Required response language ({language}): {instruction}",
                    prompt,
                )
                self.assertIn("recognized words", prompt)

    def test_audio_data_url_becomes_gemini_audio_part(self):
        audio_bytes = b"sample audio"
        request = ChatRequest(
            message="Voice message",
            lang="en-IN",
            audio=f"data:audio/webm;codecs=opus;base64,{base64.b64encode(audio_bytes).decode()}",
        )
        contents = build_gemini_contents(request, build_prompt(request, request.message))

        self.assertEqual(contents[1].inline_data.mime_type, "audio/webm")
        self.assertEqual(contents[1].inline_data.data, audio_bytes)
        self.assertIn("transcribe the spoken words", contents[0])
        self.assertIn("English only", contents[0])

    def test_invalid_audio_data_url_is_rejected(self):
        request = ChatRequest(message="Voice message", audio="not-a-data-url")

        with self.assertRaises(HTTPException) as error:
            build_gemini_contents(request, "prompt")

        self.assertEqual(error.exception.status_code, 400)

    def test_chrome_devtools_probe_does_not_404(self):
        response = TestClient(app).get(
            "/.well-known/appspecific/com.chrome.devtools.json"
        )

        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b"")


if __name__ == "__main__":
    unittest.main()
