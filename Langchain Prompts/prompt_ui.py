from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv 
import streamlit as st

load_dotenv()

model= ChatGoogleGenerativeAI(model='gemini-2.5-flash')

st.header('Ask anything')

user_innput = st.text_input("Enter your prompt")

if st.button('Send'):
    result = model.invoke(user_innput)
    st.write(result.content)