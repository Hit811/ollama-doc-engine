from fastapi import FastAPI
import requests

app = FastAPI()

OLLAMA_URL = "http://ollama:11434/api/generate"

SYSTEM_PROMPT = """
You are an AI with two modes:

1. Chat mode
2. Document mode

If user intent is to create structured content, switch to document mode.

Document mode rules:
- Output clean Markdown
- Use headings
- Use bullet points
- Use tables when useful
- No explanations outside document

Chat mode:
- Short answer
"""

def call_ollama(prompt):
    res = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": SYSTEM_PROMPT + "\n\n" + prompt,
        "stream": False
    })
    return res.json()["response"]

@app.post("/smart")
def smart(prompt: str):
    return {"content": call_ollama(prompt)}
