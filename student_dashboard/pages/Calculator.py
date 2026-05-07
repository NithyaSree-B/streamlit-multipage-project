import streamlit as st
st.title("Calculator")
st.header("This is a simple calculator app built with Streamlit.")
st.subheader("Enter two numbers and select an operation to perform:")
# Input fields for numbers
num1 = st.number_input("Enter the first number:", value=0, step=1)   
num2 = st.number_input("Enter the second number:", value=0, step=1)
# Dropdown for selecting the operation
operation = st.selectbox("Select an operation:", ["Addition", "Subtraction", "Multiplication", "Division"])
# Perform the selected operation
if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
        st.success(f"The result of {num1} + {num2} is: {result}")
    elif operation == "Subtraction":
        result = num1 - num2
        st.success(f"The result of {num1} - {num2} is: {result}")
    elif operation == "Multiplication":
        result = num1 * num2
        st.success(f"The result of {num1} * {num2} is: {result}")
    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
            st.success(f"The result of {num1} / {num2} is: {result}")
        else:
            st.error("Error: Division by zero is not allowed.")