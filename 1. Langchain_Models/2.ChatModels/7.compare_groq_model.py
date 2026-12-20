from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain recursion in 3 sentences, then give a Python example."

for name in ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]:
    model = ChatGroq(model=name, temperature=0.7)
    print(f"\n=== {name} ===")
    print(model.invoke(question).content)