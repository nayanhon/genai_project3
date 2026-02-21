import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# -----------------------------
# Step 1: Prompt Template
# -----------------------------
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant."),
        ("user", "{question}")
    ]
)

# -----------------------------
# Step 2: Page Navigation
# -----------------------------
page = st.sidebar.radio("Select Page", ["Chat", "History"])

# Initialize session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# Chat Page
# -----------------------------
if page == "Chat":
    st.title("🤖 Nayan AI Assistant")
    st.write("Type your question and get an instant response:")

    # Input text
    input_text = st.text_input("Your question:", key="chat_input")

    if input_text:
        # Step 3: Load Ollama Model
        llm = Ollama(model="gemma2:2b")
        output_parser = StrOutputParser()
        chain = prompt | llm | output_parser

        # Step 4: Generate response
        with st.spinner("Thinking... 🤔"):
            response = chain.invoke({"question": input_text})
            st.markdown("**Answer:**")
            st.write(response)

        # Save to history
        st.session_state.history.append((input_text, response))

# -----------------------------
# History Page
# -----------------------------
if page == "History":
    st.title("💬 Chat History")
    if st.session_state.history:
        for q, a in reversed(st.session_state.history):
            st.write(f"**Q:** {q}")
            st.write(f"**A:** {a}")
            st.markdown("---")
    else:
        st.info("No chat history yet. Go to the Chat page to ask questions.")