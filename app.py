import streamlit as st

st.title("Simple Streamlit App")
st.write("Hello! This is a sample Streamlit application")

name = st.text_input("Enter your name")
if name:
    st.success(f"Hello {name}! Welcome to the Streamlit EXE version.")
