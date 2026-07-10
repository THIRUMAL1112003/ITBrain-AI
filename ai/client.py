import requests

from ai.prompts import SYSTEM_PROMPT


OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen2.5:7b"


def ask_ollama(messages: list[dict[str, str]]) -> str:
    """Send the conversation to Ollama and return the assistant response."""

    ollama_messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        *messages,
    ]

    payload = {
        "model": OLLAMA_MODEL,
        "messages": ollama_messages,
        "stream": False,
        "options": {
            "temperature": 0.2,
        },
    }

    try:
        response = requests.post(
            OLLAMA_CHAT_URL,
            json=payload,
            timeout=180,
        )

        response.raise_for_status()

        response_data = response.json()

        answer = (
            response_data
            .get("message", {})
            .get("content", "")
            .strip()
        )

        if not answer:
            raise ValueError("Ollama returned an empty response.")

        return answer

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "Could not connect to Ollama. Confirm that Ollama is running."
        ) from error

    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "The AI model took too long to respond."
        ) from error

    except requests.exceptions.HTTPError as error:
        status_code = (
            error.response.status_code
            if error.response is not None
            else "unknown"
        )

        raise RuntimeError(
            f"Ollama returned an HTTP error with status {status_code}."
        ) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Ollama request failed: {error}"
        ) from error

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError(
            "Ollama returned an invalid response."
        ) from error