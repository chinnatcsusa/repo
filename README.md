# Ollama Quickstart

This repository contains a minimal Python example that talks to an Ollama server using the HTTP API. It sends a short chat prompt to the configured model and prints the response along with the duration and model name.

## Prerequisites

- Python 3.11+
- An [Ollama](https://ollama.com/) server running locally or reachable over the network
- An available model (for example `llama3`) pulled onto the Ollama server

## Setup

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Configure environment variables in a `.env` file or your shell:

   - `OLLAMA_BASE_URL` – defaults to `http://localhost:11434`
   - `OLLAMA_MODEL` – defaults to `llama3`
   - `OLLAMA_PROMPT` – defaults to `Give me a fun fact about space travel.`

## Running the demo

Start your Ollama server, then execute:

```bash
python -m src.ollama_demo
```

Example output:

```json
{
  "model": "llama3",
  "total_duration_ms": 1375,
  "reply": "Saturn's moon Titan has lakes of liquid methane and ethane."
}
```

## Project structure

- `src/ollama_demo.py` – the minimal Ollama client and CLI entry point
- `requirements.txt` – dependencies for the demo script

Feel free to expand the client with additional API options such as streaming responses or image inputs depending on your needs.
