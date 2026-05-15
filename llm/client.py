from groq import AsyncGroq
from core.config import settings
from typing import List
import traceback

# Removed the debug print that leaks the API key for safety!

_client = AsyncGroq(api_key=settings.GROQ_API_KEY)

FALLBACK_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "gemma2-9b-it",
]

async def get_groq_response(
    messages: List[dict],
    model: str = "llama-3.3-70b-versatile",
    temperature: float = 0.7,
    max_tokens: int = 1024
) -> str:
    models = [model] + [m for m in FALLBACK_MODELS if m != model]
    for m in models:
        try:
            print(f"DEBUG: Trying model {m}")
            resp = await _client.chat.completions.create(
                messages=messages,
                model=m,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=False
            )
            return resp.choices[0].message.content
        except Exception as e:
            print(f"DEBUG: Model {m} failed: {e}")
            traceback.print_exc()
            continue
    raise RuntimeError("All models exhausted")

async def stream_groq_response(
    messages: List[dict],
    model: str = "llama-3.3-70b-versatile",
    temperature: float = 0.7,
    max_tokens: int = 1024
):
    models = [model] + [m for m in FALLBACK_MODELS if m != model]
    for m in models:
        try:
            resp = await _client.chat.completions.create(
                messages=messages,
                model=m,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=True
            )
            async for chunk in resp:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
            return
        except Exception as e:
            print(f"DEBUG: Stream model {m} failed: {e}")
            continue
    raise RuntimeError("All models exhausted")