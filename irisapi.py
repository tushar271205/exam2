import pickle
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Iris Prediction API")

# Load the trained Iris model
with open("iris_model.pkl", "rb") as file:
    model = pickle.load(file)

class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

species_map = {0: "Iris-setosa", 1: "Iris-versicolor", 2: "Iris-virginica"}

@app.get("/")
def home():
    return {"message": "Iris API is running!"}

@app.post("/predict")
def predict_iris(data: IrisInput):
    features = np.array([[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]])
    prediction = model.predict(features)[0]
    species = species_map.get(prediction, str(prediction))
    return {"predicted_species": species}