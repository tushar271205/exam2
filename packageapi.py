import pickle
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Package Prediction API")

# Load the trained Package prediction model
with open("package_model.pkl", "rb") as file:
    model = pickle.load(file)

class PackageInput(BaseModel):
    cgpa: float

@app.get("/")
def home():
    return {"message": "Package API is running!"}

@app.post("/predict")
def predict_package(data: PackageInput):
    features = np.array([[data.cgpa]])
    prediction = model.predict(features)[0]
    return {
        "cgpa": data.cgpa,
        "predicted_package_lpa": round(float(prediction), 2)
    }