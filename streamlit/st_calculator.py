import streamlit as st

st.title("Calculator App created by MaxPrimeAI")

st.write('This app calculate the sum of the tow numbers')

st.header("Enter the two number to calculate")
number = st.slider("Select the first number", 0,50,10)

st.subheader("Result")
square = number * number
st.write(f"The square of {number} is :: {square}")

