# from dotenv import load_dotenv
# from langchain_openai import OpenAI

# load_dotenv()

# # if openai_api_key is not set, it will use the key from .env file
# llm = OpenAI(model = 'gpt-3.5-turbo')

# result = llm.invoke("who is the president of the USA?")

# print(result)


from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

result = llm.invoke(
    "Who is the president of the USA?"
)

print(result.content)
