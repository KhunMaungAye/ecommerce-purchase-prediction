from fastapi import FastAPI

app = FastAPI(title="Online Shoppers Purchase Prediction API")


@app.get("/health")
def health():
    return {"status": "ok"}