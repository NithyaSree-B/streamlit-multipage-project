import streamlit as st
st.title("Student Registration Form")
new_username = st.text_input("Choose a username")
new_password = st.text_input("Choose a password", type="password")
if st.button("Register"):
    if not new_username or not new_password:
        st.error("Please enter both username and password.")
    else:
        st.success(f"Registration successful for {new_username}!")
