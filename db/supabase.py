from supabase import create_client, Client
from core.config import settings
import datetime

_supabase: Client = create_client(
    settings.SUPABASE_URL,
    settings.SUPABASE_KEY
)

async def log_telemetry(request, response: str) -> None:
    """Insert a telemetry row after every LLM call."""
    try:
        _supabase.table("llm_logs").insert({
            "timestamp": datetime.datetime.utcnow().isoformat(),
            "model": request.model,
            "prompt_tokens": len(str(request.messages)),
            "completion": response[:500],  # truncate for storage
            "status": "success"
        }).execute()
    except Exception as e:
        # Telemetry must never crash the main request
        print(f"Telemetry error: {e}")