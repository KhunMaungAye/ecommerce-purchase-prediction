from fastapi import FastAPI

from app.schemas import Session

app = FastAPI(title="Online Shoppers Purchase Prediction API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(session: Session):
    return session
