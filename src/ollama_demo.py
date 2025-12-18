"""A minimal client for interacting with an Ollama server.

This script demonstrates how to send a chat prompt to an Ollama model
using the HTTP API. It intentionally avoids additional frameworks so it
can be used as a quick-start example.
"""

import json
import os
from dataclasses import dataclass
from typing import Iterable, List

import requests
from dotenv import load_dotenv


@dataclass
class ChatMessage:
    """Represents a single message exchanged with Ollama."""

    role: str
    content: str

    def as_dict(self) -> dict:
        return {"role": self.role, "content": self.content}


@dataclass
class OllamaResponse:
    """Structured response with both the raw text and metadata."""

    text: str
    model: str
    total_duration_ms: int


class OllamaClient:
    """Tiny wrapper around the Ollama HTTP API."""

    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3"):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def chat(self, messages: Iterable[ChatMessage], stream: bool = False) -> OllamaResponse:
        payload = {
            "model": self.model,
            "messages": [message.as_dict() for message in messages],
            "stream": stream,
        }

        response = requests.post(f"{self.base_url}/api/chat", json=payload, timeout=60)
        response.raise_for_status()

        body = response.json()
        return OllamaResponse(
            text=body.get("message", {}).get("content", ""),
            model=body.get("model", self.model),
            total_duration_ms=int(body.get("total_duration", 0) / 1_000_000),
        )


def build_demo_messages(user_prompt: str) -> List[ChatMessage]:
    system_message = ChatMessage(
        role="system",
        content="You are a friendly assistant who responds succinctly.",
    )
    user_message = ChatMessage(role="user", content=user_prompt)
    return [system_message, user_message]


def main() -> None:
    load_dotenv()

    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model = os.getenv("OLLAMA_MODEL", "llama3")
    prompt = os.getenv("OLLAMA_PROMPT", "Give me a fun fact about space travel.")

    client = OllamaClient(base_url=base_url, model=model)
    response = client.chat(build_demo_messages(prompt))

    print(json.dumps(
        {
            "model": response.model,
            "total_duration_ms": response.total_duration_ms,
            "reply": response.text,
        },
        indent=2,
    ))


if __name__ == "__main__":
    main()
