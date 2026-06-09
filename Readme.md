# CLI Chat Assistant

A terminal chatbot with memory built with Python + Groq API.

## Features
- Remembers full conversation history
- Streaming responses — prints word by word like ChatGPT
- Customisable system prompt — change personality in one line
- Safe API key handling with `.env`

## Setup
1. Clone the repo
2. Get a free API key from [console.groq.com](https://console.groq.com)
3. Create `.env` and add your key:
4. Run `pip install -r requirements.txt`
5. Run `python main.py`

## Tech
- Python 3.10+
- Groq API (`llama-3.3-70b-versatile`)
- `groq`
- `python-dotenv`

## How it works
Every message gets added to a `history` list which is sent to the
Groq API on every request — so the model always has full conversation
context. When you quit, the memory clears.

## Live Demo
Coming Soon!
