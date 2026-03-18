import streamlit as st
import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# 🔑 API key

st.set_page_config(page_title="ChatGPT Clone", layout="wide")

st.title("🤖 ChatGPT Clone (Groq)")

# 🧠 Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 🖥️ Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 💬 User input box (ChatGPT style)
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # 🤖 AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=st.session_state.messages
            )

            reply = response.choices[0].message.content
            st.markdown(reply)

    # Save AI response
    st.session_state.messages.append({"role": "assistant", "content": reply})