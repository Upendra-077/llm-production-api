import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")
    SUPABASE_URL: str = os.getenv("SUPABASE_URL")
    SUPABASE_KEY: str = os.getenv("SUPABASE_KEY")

    # Gemini fallback — uncomment when needed
    # GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    def validate(self):
        """Call at startup to catch missing keys early."""
        required = ["GROQ_API_KEY", "SUPABASE_URL", "SUPABASE_KEY"]
        missing = [k for k in required if not getattr(self, k)]
        if missing:
            raise ValueError(f"Missing env vars: {missing}")

settings = Settings()