import os
from dotenv import load_dotenv, dotenv_values
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import  ChatPromptTemplate
load_dotenv(override=True)

os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["LANGSMITH_TRACING"] = "false"

model = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.1,
    api_key=dotenv_values(".env").get("OPENAI_API_KEY").strip()
)


system_template = "Translate the following into {language}:"

prompt_template = ChatPromptTemplate.from_messages(
    [("system", system_template), ("user", "{text}")]
)

parser = StrOutputParser()

chain = prompt_template | model | parser

if __name__ == "__main__":
    print(chain.invoke({"language": "spanish", "text": "görüşürüz"}))