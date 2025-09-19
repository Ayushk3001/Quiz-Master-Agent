# app.py
import streamlit as st
from q_a import agent_reply  

st.set_page_config(page_title="Quiz Master (Autogen)", page_icon="🧠")
st.title("🧠 Quiz Master — Autogen")



# Initialize session state
if "chat" not in st.session_state:
    st.session_state.chat = []
    # Prime first assistant turn (asks for topic)
    first = agent_reply([])
    st.session_state.chat.append({"role": "assistant", "content": first})

# Render chat history
for m in st.session_state.chat:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# Chat input
user_msg = st.chat_input("Type your topic or answer…")
if user_msg:
    # Add user message
    st.session_state.chat.append({"role": "user", "content": user_msg})

    # Build (role, content) tuples for the backend
    history = [(m["role"], m["content"]) for m in st.session_state.chat]

    # Get assistant reply from backend
    with st.chat_message("assistant"):
        reply = agent_reply(history)
        st.markdown(reply)

    # Save assistant reply
    st.session_state.chat.append({"role": "assistant", "content": reply})

# Sidebar help
with st.sidebar:
    st.subheader("How it works")
    st.markdown(
        """
- Uses your **existing AssistantAgent** & **system prompt**
- No GroupChat/UserProxy in the UI (keeps it simple)
- UI sends full chat history each turn
- Agent flow:
  1) asks for a topic  
  2) asks MCQs (4 options)  
  3) waits for your answer  
  4) evaluates & explains  
  5) asks to continue/stop
"""
    )
