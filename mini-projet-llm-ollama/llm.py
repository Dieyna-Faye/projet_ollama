"""Communication avec Ollama via son API HTTP."""
import json

import requests

from config import OLLAMA_URL, TIMEOUT


class OllamaError(Exception):
    """Erreur lisible par l'utilisateur."""


def list_models():
    """Retourne les noms des modèles installés."""
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except (requests.RequestException, ValueError) as e:
        raise OllamaError(
            f"Ollama est injoignable sur {OLLAMA_URL}. "
            "Lancez « ollama serve » puis rechargez la page."
        ) from e


def stream_chat(model, messages, temperature):
    """Envoie la conversation et produit la réponse morceau par morceau."""
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }
    try:
        with requests.post(f"{OLLAMA_URL}/api/chat", json=payload,
                           stream=True, timeout=TIMEOUT) as r:
            if not r.ok:
                raise OllamaError(f"Erreur Ollama {r.status_code} : {r.text}")
            for line in r.iter_lines():
                if not line:
                    continue
                data = json.loads(line)
                if "error" in data:
                    raise OllamaError(data["error"])
                yield data.get("message", {}).get("content", "")
    except requests.Timeout as e:
        raise OllamaError("Le modèle met trop de temps à répondre.") from e
    except (requests.RequestException, ValueError) as e:
        raise OllamaError("La communication avec Ollama a échoué.") from e
