import streamlit as st
import pickle
import pandas as pd

# Load Model
model = pickle.load(open("shopping_return_model.pkl", "rb"))

st.title("Online Shopping Return Prediction")

# User Inputs
customer_age = st.number_input("Customer Age", 18, 70, 25)

product_category = st.selectbox(
    "Product Category",
    ["Beauty", "Electronics", "Fashion", "Grocery", "Home"]
)

product_price = st.number_input("Product Price", 100, 50000, 2500)

discount = st.number_input("Discount Percentage", 0, 50, 10)

payment_method = st.selectbox(
    "Payment Method",
    ["Card", "COD", "UPI", "Wallet"]
)

delivery_days = st.number_input("Delivery Days", 1, 10, 3)

previous_returns = st.number_input("Previous Returns", 0, 5, 0)

# Encode Inputs (same order as training)
category = {
    "Beauty": 0,
    "Electronics": 1,
    "Fashion": 2,
    "Grocery": 3,
    "Home": 4
}

payment = {
    "Card": 0,
    "COD": 1,
    "UPI": 2,
    "Wallet": 3
}

input_data = pd.DataFrame([[
    customer_age,
    category[product_category],
    product_price,
    discount,
    payment[payment_method],
    delivery_days,
    previous_returns
]], columns=[
    "Customer_Age",
    "Product_Category",
    "Product_Price",
    "Discount_Percentage",
    "Payment_Method",
    "Delivery_Days",
    "Previous_Returns"
])

# Prediction
if st.button("Predict"):
    prediction = model.predict(input_data)

    st.success(f"Prediction : {prediction[0]}")
