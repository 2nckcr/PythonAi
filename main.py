import os

from dotenv import load_dotenv, dotenv_values, get_key

load_dotenv()

print(dotenv_values(".env").get("OPENAI_API_KEY"))
