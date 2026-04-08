from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding= GoogleGenerativeAIEmbeddings(model='models/gemini-embedding-001',output_dimensionality=32 )

documents = [
    "My name is Meet Agrawal",
    "I am from Amgaon",
    "I am studying AIML"
]

result = embedding.embed_documents(documents)

print(str(result))

