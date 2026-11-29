"""Local Ollama API client."""

import json
import urllib.error
import urllib.request

from .config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT


class OllamaClient:
    def __init__(self, model=OLLAMA_MODEL):
        self.model = model

    def chat(self, messages):
        url = f"{OLLAMA_BASE_URL}/api/chat"

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": 0.7
            }
        }

        request = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urllib.request.urlopen(
                request, timeout=OLLAMA_TIMEOUT
            ) as response:
                result = json.loads(response.read().decode("utf-8"))

            return result["message"]["content"]

        except urllib.error.URLError as exc:
            raise ConnectionError(
                f"Could not connect to Ollama: {exc}"
            ) from exc
        except (KeyError, json.JSONDecodeError) as exc:
            raise RuntimeError(
                "Ollama returned an unexpected response."
            ) from exc
