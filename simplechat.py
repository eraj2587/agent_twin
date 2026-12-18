import os

from requests.models import ContentDecodingError
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
google_api_key = os.getenv('GOOGLE_API_KEY')
MODEL_NAME = "gemini-3.1-flash-lite"

client = OpenAI(api_key=google_api_key, base_url=GEMINI_BASE_URL)

def chatWithMe(msg):
    inputmsg = [{"role": "user", "content":msg}]
    response = client.chat.completions.create(model=MODEL_NAME, messages=inputmsg)
    print(response.choices[0].message.content)




