from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
prompt = ChatPromptTemplate.from_messages(
    [
        ("system",'you are helpful assistant. please resond to the question tasked.'),
        ("user","question:{question}")
    ]
)
st.title('langchain demo chat with gemma2:2b')
input_text = st.text_input('what question do you have in mind')

llm = Ollama(model="gemma2:2b")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text: 
    st.write(chain.invoke({"question":input_text}))