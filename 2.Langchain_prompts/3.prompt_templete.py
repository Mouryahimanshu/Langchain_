from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatGoogleGenerativeAI(model = "gemini-3.8-flash")

template1 = PromptTemplate(
    template = 'Greet this person in 5 language.the name of the person is {name}',
    input_variables=['name']
)

prompt = template1.invoke({'name':'nitish'})
print(prompt)
result = model.invoke(prompt)
print(result.content[0]['text'])