from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated

load_dotenv()

model = ChatGoogleGenerativeAI()

class Review(TypedDict):
    key_theme: Annotated[list[str],"Write down all the key themes discussed in the review in a list"]
    summary: Annotated[str, "A breif summary of the review"]
    sentiment: Annotated[str, "Return the sentiment of the review either positive,negative or neutral"]  

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""The MacBook Air M2 is a masterpiece of efficiency, handling complex LangChain 
and coding tasks silently without a fan. Despite having only 8GB RAM, it performs 
well with AI tools like Gemini 1.5 Flash and is great for developers in Nagpur.
""")

print(result)
print(result["summary"])
print(result["sentiment"])