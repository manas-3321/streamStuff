import streamlit as st

st.title("Simple Calculator")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

operation = st.selectbox(
    label="Select operation",
    options=["addition", "subtraction", "multiplication", "division"]
)

if st.button("Calculate"):
    if operation == "addition":
        result = num1 + num2
        st.success(f"Result: {result}")
    elif operation == "subtraction":
        result = num1 - num2
        st.success(f"Result: {result}")
    elif operation == "multiplication":
        result = num1 * num2
        st.success(f"Result: {result}")
    elif operation == "division":
        if num2 == 0:
            st.error("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            st.success(f"Result: {result}")
