import streamlit as st

st.title("Add Your Notes Here!!")


if "List_Notes" not in st.session_state:
    st.session_state["List_Notes"] = []


text = st.text_input("Enter Your Note Here!")


if st.button("Add Note"):    
    if text.strip():  
        st.session_state["List_Notes"].append(text.strip())
        st.success("Note added successfully!")
    else:
        st.warning("Please enter a valid note before adding.")

if st.session_state["List_Notes"]:
    st.subheader("Your Notes:")    
    for idx, note in enumerate(st.session_state["List_Notes"], start=1):
        st.write(f"{idx}. {note}")
  