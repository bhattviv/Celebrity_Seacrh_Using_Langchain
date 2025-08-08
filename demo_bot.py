import os
import streamlit as st
# from langchain.chat_models import ChatGroq
from langchain.schema import HumanMessage
from constants import groq_api_key  # Make sure you save it in a secure way
from langchain_groq import ChatGroq

# Set API Key
os.environ["GROQ_API_KEY"] = groq_api_key

# Streamlit UI
st.title('Langchain Demo With Groq API')
input_text = st.text_input("Search the topic you want")

# Groq LLM Setup
llm = ChatGroq(
    temperature=0.7,
    model_name="llama3-8b-8192",  # Options: llama3-70b-8192, mixtral-8x7b-32768, gemma-7b-it
)

# Handle user input
if input_text:
    response = llm([HumanMessage(content=input_text)])
    st.write(response.content)
