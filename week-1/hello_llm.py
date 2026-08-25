
role="user"
prompt = input("enter your prompt")
# content="suggest me the name of my food brand"


# message_system={
#     "role":"system",
#     "content":"you are a brand manager"
# }



message={
    "role":"user",
    "content":prompt
}

# combined message = [system prompt , user prompt ]
messages = [message]
# response = get_response(messages)
# print(data)
# usage = response.usage
# print(usage)
# usages_dic = {
#     "prompt_token" : usage.prompt_tokens,
#     "Completion Tokens": usage.completion_tokens,
#     "Total Tokens": usage.total_tokens
# }


answer = response.choices[0].message.content
print(answer)



    




    
    




