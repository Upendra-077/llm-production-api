from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router as api_router
from core.config import settings

# Validate env vars at startup — fail fast
settings.validate()

app = FastAPI(
    title="Production LLM API",
    description="A robust, streaming LLM gateway",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend-website.com", "http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    """Cloud providers hit this to verify the server is alive."""
    return {"status": "healthy", "service": "LLM API"}