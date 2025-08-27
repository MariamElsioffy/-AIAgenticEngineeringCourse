import os
from dotenv import load_dotenv 
from openai import OpenAI
from pypdf import PdfReader
load_dotenv(override=True)

#check if the key is valid
openai_api_key=os.getenv('OPENAI_API_KEY')
if openai_api_key:
    print(f"key exist and begin with {openai_api_key[:8]}")
else:
    print("there is no key") 

#read the cv
reader=PdfReader("mariamCV.pdf")
cv_text = ""
for page in reader.pages:
    cv_text+=page.extract_text()+"\n"
#system prompt
system_prompt=f"""You are my assistant . You are responsible for replay to questions about my carees . 
                You have my cv in {cv_text}., use it to replay"""
#model name
model_name ="gpt-oss-20b"
#create the client
LLMclient = OpenAI(
      base_url="https://openrouter.ai/api/v1",
      api_key=openai_api_key,
    )
#loop to ask the user for a question
while True:
    user_prompt=input("Enter your Question")
    if user_prompt=="exit":
       break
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
    print(response.choices[1].message.content)