
from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
from pathlib import Path

# Create FastAPI application
app = FastAPI(title="Iris Flower Prediction API")

# Load the trained ML model
BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "iris_model.pkl")


# Define the four inputs expected from the user
class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0, description="Sepal length in cm")
    sepal_width: float = Field(gt=0, description="Sepal width in cm")
    petal_length: float = Field(gt=0, description="Petal length in cm")
    petal_width: float = Field(gt=0, description="Petal width in cm")


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to the Iris Flower Prediction API"}


@app.get("/health")
@app.head("/health")
def health_check():
    return {"message": "Healthy"}


# Prediction endpoint
@app.post("/predict")
def predict_flower(data: IrisInput):

    input_data = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]

    prediction = int(model.predict(input_data)[0])

    flower_names = ["setosa", "versicolor", "virginica"]
    flower_name = flower_names[prediction]

    return {
        "flower_name": flower_name,
        "class_number": prediction
    }
