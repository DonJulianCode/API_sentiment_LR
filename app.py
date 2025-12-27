
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Sentiment Analysis API")

model = joblib.load("sentiment_model_lr.joblib")

class TextInput(BaseModel):
    text: str
    threshold: float = 0.65

@app.post("/predict")
def predict_sentiment(data: TextInput):
    probs = model.predict_proba([data.text])[0]
    pred = int(np.argmax(probs))
    confidence = probs[pred]

    if confidence < data.threshold:
        sentiment = "neutro"
    else:
        sentiment = "positivo" if pred == 1 else "negativo"

    return {
        "sentiment": sentiment,
        "confidence": float(confidence),
        "prob_negativo": float(probs[0]),
        "prob_positivo": float(probs[1])
    }
