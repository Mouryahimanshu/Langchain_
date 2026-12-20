from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model = 'gemini-embedding-2-preview')

vector = embedding.embed_query("Delhi is the capital of India")
print(vector)   # 1536

docs = ["Delhi is the capital of India", "Paris is the capital of France"]

vectors = embedding.embed_documents(docs)

print(vectors)