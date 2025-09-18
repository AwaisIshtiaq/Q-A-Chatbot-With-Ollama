from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama 
import streamlit as  st 

import os 
from dotenv import load_dotenv
load_dotenv()


os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRAKING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Q&A ChatBot With Ollama"


# prompt templating

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","Your are helpful assistant. Please response to the user queries."),
        ("user", "question:{question}")
    ]
)

# make a function for the main functionality of the app

def generate_response(question,engine, temperature, max_tokens):
    llm = Ollama(model=engine)
    output_parser = StrOutputParser()
    chain = prompt|llm|output_parser
    answer = chain.invoke({"question":question})
    return answer

# Creating Streamlit APP

# title 
st.write("Enhanced Q&A ChatBot WIth Ollama")

# Select the Ollama model
engine= st.sidebar.selectbox("Select Ollama Model", ["mistral","gemma3"])


# Adjust response Parameter
temperature =  st.sidebar.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7)
max_tokens = st.sidebar.slider("Max Tokens", min_value = 50, max_value=300, value= 150)

# main interface for user
st.write("Go a head and ask the question")
user_input = st.text_input("You: ")

if user_input:
    response = generate_response(user_input,engine, temperature, max_tokens )
    st.write(response)
else:
    st.write("Please provide the  User Input ")
