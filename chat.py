from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()
client              = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat(history: list) -> str:
    response        = client.chat.completions.create(
    model           = "llama-3.3-70b-versatile",
    messages        = history,
    stream          = True 
    )
    full_response   = "" 
    for chunk in response:
        delta       = chunk.choices[0].delta.content
        if delta :
            print(delta, end ="", flush=True)
            full_response += delta
    print()
    return full_response