# app.py
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import numpy as np

# -----------------------
# 1️⃣ Load model & target scaler
pipeline = joblib.load("laptop_price_model.pkl")
scaler_y = joblib.load("target_scaler.pkl")

# -----------------------
# 2️⃣ Initialize FastAPI
app = FastAPI(
    title="Laptop Price Predictor API",
    description="Predict laptop price based on specs",
    version="1.0"
)

# -----------------------
# 3️⃣ Define Pydantic model for input
class LaptopSpecs(BaseModel):
    Company: str
    TypeName: str
    Inches: float
    ScreenResolution: str
    Cpu: str
    Ram: int      # GB
    Memory: str
    Gpu: str
    OpSys: str
    Weight: float # kg

# -----------------------
# 4️⃣ Prediction endpoint
@app.post("/predict")
def predict_price(laptop: LaptopSpecs):
    # Convert input to DataFrame
    input_df = pd.DataFrame([laptop.dict()])
    
    # Predict (scaled)
    pred_scaled = pipeline.predict(input_df)
    
    # Convert back to original price
    pred_price = scaler_y.inverse_transform(pred_scaled.reshape(-1,1))[0][0]
    
    return {"Predicted_Price_Euros": round(pred_price, 2)}

# -----------------------
# Optional: root endpoint
@app.get("/")
def root():
    return {"message": "Laptop Price Predictor API is running!"}
