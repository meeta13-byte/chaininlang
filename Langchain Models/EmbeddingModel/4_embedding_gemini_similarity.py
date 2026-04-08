from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model='models/gemini-embedding-001' , output_dimensionality=300)

document = [
    "The sentence 'Delhi is the capital of India' is now represented as a dense numerical vector." ,
    "Your MacBook Air's M2 chip will process this HuggingFace model locally without needing an API key.",
    "This specific 'all-MiniLM-L6-v2' model converts your text into a list of exactly 384 floating-point numbers.",
    "You can now use this vector to perform semantic searches or calculate similarity against other text strings.",
    "Using local embeddings is a great way to maintain data privacy while building your LangChain applications."
]

query = 'Tell me about my macbook'

doc_embeddings  =  embedding.embed_documents(document)
query_embedding = embedding.embed_query(query)

scores = cosine_similarity([query_embedding],doc_embeddings)[0]

index , score = sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]

print(query)
print(document[index])
print("Similarity score is : ",score)