from lib.get_response import get_response
from pydantic import BaseModel

class Info( BaseModel):
    name:str
    email:str
    phone: int




# schema 
info_schema = Info.model_json_schema()


data = "hey my name is Lochan Kumar and this is my email lochasaroy38@gmail.com and my mobile number is 83304"

system_prompt  = f''' return output in json formate matching with this  schema {info_schema}'''
system_message  = {
    "role":"system",
    "content":system_prompt
}


user_prompt = f'''this is a customer info please extract the info from {data}'''
user_message = {
    "role": "user",
    "content": user_prompt
} 

messages = [system_message, user_message]


response = get_response(messages,1)
answer = response.choices[0].message.content

import json

# ans = json.loads(answer)

print(answer)