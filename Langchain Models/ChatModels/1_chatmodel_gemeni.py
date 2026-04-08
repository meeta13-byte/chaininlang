from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature = 0 , max_output_tokens = 10 )

result = model.invoke("Write 5 line poem on cricket")

print(result.content)
