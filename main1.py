
from fastapi import FastAPI

app = FastAPI()

# GET endpoint
@app.get("/hello")
def hello():
    return {
        "message": "Hello World!"
    }
