import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model  



load_dotenv()


#  Dimag bnao 
model = init_chat_model(
    "openai:openai/gpt-5.4-nano"
)

response = model.invoke("Tell me What is langchain in one line ")