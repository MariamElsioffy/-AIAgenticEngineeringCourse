#Webpage summerizer Agent

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # load variables from .env


#check if the key is valid
openai_api_key=os.getenv('OPENAI_API_KEY')
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY is not set")



#model name
model_name ="gpt-oss-20b"
#create the client
LLMclient = OpenAI(
      base_url="https://openrouter.ai/api/v1",
      api_key=openai_api_key,
    )



#loop to ask the user for a question
while True:
    user_prompt=input("Enter your URL of website u wanna summerize  ! ")
    if user_prompt=="exit":
       break
    #create the client
    system_prompt=f"""You are my assistant . You are responsible for summerize the webpage . 
                You have the url of the webpage in {user_prompt}, use it to replay"""
    #create the response
    response= LLMclient.chat.completions.create(
      extra_headers={
        "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
        "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
      },
      extra_body={},
      model="openai/gpt-oss-20b:free",
      messages=[{"role" :"system","content":system_prompt},{"role":"user","content":user_prompt }]
      
    )
    print(response.choices[0].message.content)
    