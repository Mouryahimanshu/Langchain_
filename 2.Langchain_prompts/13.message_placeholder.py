from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = "gemini-3.8-flash")

chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_histroy = []

with open('chat_history.txt') as f:
    chat_histroy.extend(f.readlines())

# print(chat_histroy)

prompt = chat_template.invoke({'chat_history':chat_histroy,'query':'where is my refund'})
# print(prompt)

result = model.invoke(prompt)
print(result.content[0]['text'])