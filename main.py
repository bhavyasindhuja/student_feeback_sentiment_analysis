from fastapi import FastAPI
from pydantic import BaseModel
from model import predict_sentiment

app = FastAPI()

class FeedbackRequest(BaseModel):
    feedback: str

@app.get("/")
def home():
    return {"message": "Student Sentiment API is running"}

# Prediction API
@app.post("/predict")
def analyze_sentiment(request: FeedbackRequest):
    result = predict_sentiment(request.feedback)
    return {
        "feedback": request.feedback,
        "sentiment": result
    }