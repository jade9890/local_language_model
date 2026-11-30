
import streamlit as st
import requests

st.set_page_config(page_title="Gemma3", layout="wide")
st.title("Gemma3 LLM")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask your question...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tech-writer",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()
        reply = data["response"]

        st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

if "chats" not in st.session_state:
    st.session_state.chats = {
        "Chat 1": []
    }

if "current_chat" not in st.session_state:
    st.session_state.current_chat = "Chat 1"

with st.sidebar:
    st.title("Chat History")

    if st.button("+ New Chat"):
        chat_name = f"Chat {len(st.session_state.chats) + 1}"
        st.session_state.chats[chat_name] = []
        st.session_state.current_chat = chat_name
        st.rerun()

    for chat_name in st.session_state.chats:
        if st.button(chat_name):
            st.session_state.current_chat = chat_name
            st.rerun()

messages = st.session_state.chats[
    st.session_state.current_chat
]