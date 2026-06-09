import google.generativeai as genai
from dotenv import load_dotenv
import os
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model                = genai.GenerationConfig(
model_name           = "gemini-1.5-flash",
system_instructions  = "You are a helpful assistant. Be concise and clear.")

def chat(history : list) -> str:
    chat_session     = model.start_chat( history = history[:1])
    last_message     = history[-1]["parts"]
    response         = chat_session.send_message(last_message, stream =True )
    full_response    = ""
    for chunk in response :
        print(chunk.text , end = "" , flush = True)
        full_response += chunk.text
    print()
    return full_response