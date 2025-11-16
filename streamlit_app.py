import streamlit as st
import requests

# -----------------------
st.set_page_config(page_title="Laptop Price Predictor", layout="centered")
st.title("💻 Laptop Price Predictor")
st.write("Enter laptop specs and get predicted price in Euros")

# -----------------------
# User inputs
Company = st.selectbox("Company", ["Apple", "Dell", "HP", "Asus", "Acer", "Lenovo", "MSI", "Chuwi", "Google", "Samsung"])
TypeName = st.selectbox("TypeName", ["Ultrabook", "Notebook", "Gaming", "2 in 1 Convertible", "Workstation"])
Inches = st.number_input("Screen size (Inches)", min_value=10.0, max_value=20.0, step=0.1)
ScreenResolution = st.selectbox("ScreenResolution", ["Full HD 1920x1080", "IPS Panel Retina Display 2560x1600", "1440x900", "Touchscreen 1366x768", "4K UHD 3840x2160"])
Cpu = st.selectbox("Cpu", ["Intel Core i5 7200U 2.5GHz", "Intel Core i7 2.7GHz", "Intel Core i5 1.8GHz", "AMD Ryzen 5", "Intel Core i3"])
Ram = st.number_input("Ram (GB)", min_value=2, max_value=64, step=2)
Memory = st.selectbox("Memory", ["256GB SSD", "512GB SSD", "1TB HDD", "128GB Flash Storage"])
Gpu = st.selectbox("Gpu", ["Intel HD Graphics 620", "Intel Iris Plus Graphics 650", "AMD Radeon Pro 455"])
OpSys = st.selectbox("OpSys", ["Windows 10", "macOS", "No OS"])
Weight = st.number_input("Weight (kg)", min_value=0.5, max_value=5.0, step=0.1)

# -----------------------
# Prediction button
if st.button("Predict Price"):
    # Prepare payload for API
    payload = {
        "Company": Company,
        "TypeName": TypeName,
        "Inches": Inches,
        "ScreenResolution": ScreenResolution,
        "Cpu": Cpu,
        "Ram": Ram,
        "Memory": Memory,
        "Gpu": Gpu,
        "OpSys": OpSys,
        "Weight": Weight
    }
    
    # API URL (make sure FastAPI is running)
    api_url = "http://127.0.0.1:8000/predict"
    
    # Call API
    response = requests.post(api_url, json=payload)
    
    if response.status_code == 200:
        pred_price = response.json()["Predicted_Price_Euros"]
        st.success(f"💰 Predicted Laptop Price: €{pred_price}")
    else:
        st.error("❌ Prediction failed. Check if API is running.")
