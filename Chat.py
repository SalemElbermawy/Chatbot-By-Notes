import os
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(
    page_title="🌟 CHATBOT",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ChatBot AI")
st.markdown("💬 **Talk with your AI assistant!**")

if "model" not in st.session_state:
    st.session_state["model"] = OpenAI(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state["messages"] = []

st.sidebar.title("⚙️ Model Parameters")
temp = st.sidebar.slider("Temperature 🌡️", min_value=0.0, max_value=2.0, value=0.7, step=0.1)
max_tokens = st.sidebar.slider("Max Tokens 📝", min_value=1, max_value=4096, value=256)

for message in st.session_state["messages"]:
    if message["role"] == "user":
        with st.chat_message("user"):
            st.markdown(f"🧑‍💻 **You:** {message['content']}")
    else:
        with st.chat_message("assistant"):
            st.markdown(f"🤖 **Assistant:** {message['content']}")

if prompt := st.chat_input("Type your message here ✍️"):
    st.session_state["messages"].append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(f"🧑‍💻 **You:** {prompt}")

    with st.chat_message("assistant"):
        client = st.session_state["model"]
        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": msg["role"], "content": msg["content"]} for msg in st.session_state["messages"]],
            temperature=temp,
            max_tokens=max_tokens,
            stream=True,
        )
        response = st.write_stream(stream)

    st.session_state["messages"].append({"role": "assistant", "content": response})
