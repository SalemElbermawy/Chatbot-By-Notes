from openai import OpenAI
import streamlit as st


st.title("CHATBOT")

if "model" not in st.session_state:
    st.session_state["model"]=OpenAI(api_key=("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"))

if "messages" not in st.session_state:
    st.session_state["messages"]=[]

st.sidebar.title("Model_parameters")
temp=st.sidebar.slider("TEMP",min_value=0.0,max_value=2.0,value=0.7,step=0.1)
max_tokens=st.sidebar.slider("Max Tokens",min_value=1,max_value=4096,value=256)




for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])  
if prompt := st.chat_input("enter your message:"):
    st.session_state["messages"].append({"role":"user","content":prompt})

    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        client=st.session_state["model"]
        stream=client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                ({"role":message["role"],"content":message["content"]}) for message in st.session_state["messages"]
            ],
            temperature=temp,
            max_tokens=max_tokens,
            stream=True,
        )
        response=st.write_stream(stream)
    st.session_state["messages"].append({"role":"assistant","content":response})   
