import os
from dotenv import load_dotenv
load_dotenv('.env')

from langchain.chat_models import init_chat_model

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

model = init_chat_model("gpt-4.1")

response = model.invoke("Why do parrots talk?")

print(response)