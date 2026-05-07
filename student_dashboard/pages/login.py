import streamlit as st
st.title("Login Page")
username = st.text_input("Username")
password = st.text_input("Password", type="password")
if st.button("Login"):
    if not username or not password:
        st.error("Please enter both username and password.")
    else:
        st.success(f"Login successful for {username}!")