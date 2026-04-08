from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
 # from langchain_google_genai import ChatGoogleGenerativeAI

 # chat_template = ChatPromptTemplate([
 #  SystemMessage(content='you are a helpful {domain} expert'),
 #  HumanMessage(content='Explain in simple terms, what it {topic}')
 #])

chat_template = ChatPromptTemplate([
    ('system','you are a helpful {domain} expert'),
    ('human','Explain in simple terms, what it {topic}')
])

prompt = chat_template.invoke({'domain':'cricket','topic':'fouls'})

print(prompt)