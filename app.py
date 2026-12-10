import streamlit as st
import os 
from auth.login import authenticate
from rag.ingest import ingest_pdf
from rag.retriever import get_context
from rag.llm import ask_llm

#page config
st.set_page_config(page_title = "🏦 Banking AI Assistant",layout="wide")
st.set_page_config(page_title = "🏦 Banking AI Assistant",layout="wide")

st.title("🏦 Banking GenAI Assistant")

st.sidebar.header("Login")
username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")
if st.sidebar.button("Login"):

    role = authenticate(username, password)
    if role:

        st.success(f"Welcome {username}")
        st.info(f"Role : {role}")

#pdf upload
    uploaded_file = st.file_uploader("Upload Banking PDF", type=["pdf"])

    if uploaded_file:

        os.makedirs("data",exist_ok=True)
        file_path = os.path.join("data", uploaded_file.name)

        with open(file_path,"wb") as f:
            f.write(uploaded_file.getbuffer())

        result = ingest_pdf(file_path)
        st.success(result)
#ask question
question = st.text_input("Ask Banking Question :")
if st.button("Ask Question"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching..."):
            context = get_context(question) 
            answer = ask_llm(question, context)
        st.subheader("Answer:")
        st.write(answer)