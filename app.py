import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

# Page config
st.set_page_config(page_title="Gemini LCEL Chatbot", page_icon="🤖")

st.title("🤖 Gemini LCEL Chatbot")

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    ("human", "{question}")
])

# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# Output parser
output_parser = StrOutputParser()

# LCEL Chain
chain = prompt | llm | output_parser

# User input
user_input = st.text_input("Ask your question:")

if st.button("Ask"):
    if user_input:
        with st.spinner("Thinking..."):
            response = chain.invoke({"question": user_input})
        st.success("Answer:")
        st.write(response)
    else:
        st.warning("Please enter a question")
