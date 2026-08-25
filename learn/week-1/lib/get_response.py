import os 
from pathlib import Path
from dotenv import load_dotenv
import json
from groq import Groq

load_dotenv()


my_api_key = os.getenv("GORQ_API_KEY")
print(my_api_key)
# if not my_api_key:
#     raise ValueError("api not found")

# client = Groq(api_key=my_api_key)
# model="qwen/qwen3.6-27b"


# def get_response(messages, temp=0):
    
    
#     response = client.chat.completions.create(
#         model=model,
#         messages=messages,
#         temperature=temp,
#         extra_body={
#         "reasoning_format": "hidden" 
#     })
#     return response
    