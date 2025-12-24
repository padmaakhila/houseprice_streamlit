import streamlit as st

# Main Title
st.title("My First Streamlit App")

# ---------------- House Price Estimator ----------------
st.header("Simple House Price Estimator")

st.markdown(
    "**Formula:**  \n"
    "Price = Area × 7000 + Bedrooms × 1000 + Bathrooms × 1000 + Parking × 1500"
)

area = st.number_input("Enter Area (in square feet):", min_value=0.0)
bedrooms = st.number_input("Number of Bedrooms:", min_value=0, step=1)
bathrooms = st.number_input("Number of Bathrooms:", min_value=0, step=1)
parking = st.number_input("Number of Parking Lots:", min_value=0, step=1)

if st.button("Calculate House Price"):
    price = area * 7000 + bedrooms * 1000 + bathrooms * 1000 + parking * 1500
    st.success(f"Estimated Price: ₹{price:,.2f}")

# ---------------- Greeting Section ----------------
st.header("Greeting App")

name = st.text_input("Enter your name:")

if st.button("Say Hello"):
    st.write(f"Hello, {name}!  Welcome to Streamlit.")

age = st.slider("Select your age:", 1, 100)
st.write(f"Your age is: {age}")
