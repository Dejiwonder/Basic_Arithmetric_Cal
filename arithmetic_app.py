### REAL LIFE EXAMPLE OF LOGGING, HANDLING EXCEPTION AND USING STREAMLIT


import streamlit as st
import logging

# Setup logging
logging.basicConfig(
    filename='streamlit_arithmetic.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Arithmetic functions
def add(a, b):
    logging.debug(f"Adding {a} + {b}")
    return a + b

def subtract(a, b):
    logging.debug(f"Subtracting {a} - {b}")
    return a - b

def multiply(a, b):
    logging.debug(f"Multiplying {a} * {b}")
    return a * b

def divide(a, b):
    logging.debug(f"Dividing {a} / {b}")

    try:
        return a / b
    except ZeroDivisionError:
        logging.error("Division by zero attempted.")
        return "Error: Cannot divide by zero"

#Streamlit UI
st.title("🧮 Arithmetic App with Logging")


a = st.number_input("Enter first number", value=0.0)
b = st.number_input("Enter second number", value=0.0)
operation = st.selectbox("Choose operation", ["Add", "Subtract", "Multiply", "Divide"])


if st.button("Calculate"):
    try:
        if operation == "Add":
            result = add(a, b)
        elif operation == "Subtract":
            result = subtract(a, b)
        elif operation == "Multiply":
            result = multiply(a, b)
        elif operation == "Divide":
            result = divide(a, b)

        st.success(f"Result: {result}")
        logging.info(f"Operation: {a} {operation} {b} = {result}")

    except Exception as e:
        st.error("An unexpected error occurred.")
        logging.critical(f"Unexpected error: {e}")