from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from api.schemas import ChatRequest, ChatResponse
from llm.client import get_groq_response, stream_groq_response
from db.supabase import log_telemetry

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = await get_groq_response(
            messages=[m.dict() for m in request.messages],
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        # Assuming log_telemetry is properly configured as async
        await log_telemetry(request, response)
        
        return ChatResponse(content=response, model=request.model)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    return StreamingResponse(
        stream_groq_response(
            messages=[m.dict() for m in request.messages],
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        ),
        media_type="text/event-stream"
    )