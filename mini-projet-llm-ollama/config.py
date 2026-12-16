"""Paramètres de l'application."""
import os

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = "llama3.2:3b"
DEFAULT_TEMPERATURE = 0.7
TIMEOUT = 120  # secondes
DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant utile et précis. Réponds en français, clairement. "
    "Si tu ne sais pas, dis-le."
)
