import os 
from dotenv import load_dotenv
from openai import OpenAI
import os
from pathlib import Path
from dotenv import load_dotenv

# 1. Load the .env file
# Adjusted to look for .env in the project root
project_root = Path(__file__).parent.parent
load_dotenv(dotenv_path=project_root / ".env")

# 2. Initialization of the AI Client
# Updated variable name to match your specific .env key
API_KEY = os.getenv("X_API_KEY")
MODEL_NAME = "grok-4-1-fast-reasoning"  # The balanced model for speed and logic

if not API_KEY:
    raise ValueError("X_API_KEY not found in environment. Check your .env file.")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.x.ai/v1",
)

def get_XAI_Response(chat_history: list):
    # CRITICAL: 'messages' must be a LIST of DICTIONARIES
    messages = [{"role": "system", "content": "You are a helpful assistant."}] + chat_history
    
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME, # Try 'grok-beta' first as it is the most stable ID
            messages=messages,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        # This will print the REAL error in your terminal
        print(f"--- XAI ERROR LOG --- \n{e}\n----------------------")
        return f"Brain Error: {str(e)}"
# def get_XAI_Response(prompt : str):
#     """
#     Sends a prompt to Grok 4.1 Fast and returns the text response.
#     Supports basic conversation history for chatbot functionality.
#     """
#     messages={"role":"system", "content":"You are a helpful, concise AI assistant" }
#     try:
#         response = client.chat.completions.create(
#             model=MODEL_NAME,
#             messages=messages,
#             temperature=0.7,  # 0.7 is a good balance for natural chat
#             stream=False      # Set to True if you want a typing effect later
#         )
#     except Exception as e:
#         print(f"Connection Error: {e}")
#         return "I'm having trouble connecting to my brain right now. Please try again."
#     return response.choices[0].message.content
if __name__ == "__main__":
    main()
