"""Shared LLM factory. Uses Google Gemini (free tier via Google AI Studio)."""
import os

from langchain_google_genai import ChatGoogleGenerativeAI

# gemini-2.5-flash is available on the free tier. For higher free-tier request
# limits at slightly lower quality, set GEMINI_MODEL=gemini-2.5-flash-lite.
DEFAULT_MODEL = "gemini-3.5-flash-lite"


def get_llm(temperature: float = 0.3) -> ChatGoogleGenerativeAI:
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is not set. Get a free key at "
            "https://aistudio.google.com/apikey and add it to .env "
            "(or Streamlit Secrets)."
        )

    return ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", DEFAULT_MODEL),
        google_api_key=api_key,
        temperature=temperature,
        # Free tier is rate limited (requests per minute); retry with backoff
        # on 429s instead of failing the whole pipeline.
        max_retries=6,
    )
