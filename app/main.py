from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI

from app.schemas import Session, Prediction

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "purchase_model.joblib"
model = joblib.load(MODEL_PATH)

app = FastAPI(title="Online Shoppers Purchase Prediction API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=Prediction)
def predict(session: Session):
    data = pd.DataFrame([session.model_dump()])
    probability = model.predict_proba(data)[0, 1]
    return Prediction(
        will_purchase=probability >= 0.5,
        probability=round(float(probability), 3),
    )

