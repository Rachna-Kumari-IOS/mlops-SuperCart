
import streamlit as st
import pandas as pd
import joblib
from huggingface_hub import hf_hub_download

#Load model
model_path = hf_hub_download(
    repo_id="RachnaKumari/sales-forecast-model",
    filename="best_sales_model.pkl",
    repo_type="model"
)

model = joblib.load(model_path)

st.title(" SuperKart Sales Forecast")

#Inputs
product_id = st.text_input("Product ID", "FDX07")
product_weight = st.number_input("Product Weight", 0.0)
product_sugar = st.selectbox("Sugar Content", ["Low Sugar","Regular","No Sugar"])
allocated_area = st.number_input("Allocated Area", 0.0)
product_type = st.selectbox("Product Type", ["Dairy","Snack Foods","Soft Drinks","Meat"])

product_mrp = st.number_input("Product MRP", 0.0)

store_id = st.text_input("Store ID", "OUT049")
store_year = st.number_input("Store Establishment Year", 1980, 2030, 2000)
store_size = st.selectbox("Store Size", ["Small","Medium","High"])
store_city = st.selectbox("City Type", ["Tier 1","Tier 2","Tier 3"])
store_type = st.selectbox("Store Type", ["Supermarket Type1","Supermarket Type2","Departmental Store","Food Mart"])

if st.button("Predict"):

    sample = pd.DataFrame([{
        "Product_Id": product_id,
        "Product_Weight": product_weight,
        "Product_Sugar_Content": product_sugar,
        "Product_Allocated_Area": allocated_area,
        "Product_Type": product_type,
        "Product_MRP": product_mrp,
        "Store_Id": store_id,
        "Store_Establishment_Year": store_year,
        "Store_Size": store_size,
        "Store_Location_City_Type": store_city,
        "Store_Type": store_type,
        "__index_level_0__": 0
    }])

    pred = model.predict(sample)[0]
    st.success(f"Predicted Sales: ₹ {pred:,.2f}")
