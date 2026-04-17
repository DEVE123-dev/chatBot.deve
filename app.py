import streamlit as st

st.title("Hello Streamlit!")

st.write("Welcome to your Streamlit app powered by uv!")

name = st.text_input("What's your name?")

if name:
    st.write(f"Hello, {name}! 👋")

st.button("Click me!")
