import streamlit as st
st.header("Save Form Data")
name = st.text_input("Enter your Name")
email = st.text_input("Enter your Email")
message = st.text_area("Enter your Message")
if st.button("Save data"):
    with open("form_data.csv", "a") as f:
        f.write(f"Name: {name},Email: {email},Message: {message}\n")
    st.success("Data saved successfully!")
    