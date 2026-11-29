from fastapi.testclient import TestClient

from app.main import app
from app.schemas import Session

client = TestClient(app)

EXAMPLE = Session.model_config["json_schema_extra"]["examples"][0]


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_returns_prediction():
    response = client.post("/predict", json=EXAMPLE)

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["will_purchase"], bool)
    assert 0 <= body["probability"] <= 1


def test_predict_likely_buyer():
    response = client.post("/predict", json=EXAMPLE)

    assert response.json()["will_purchase"] is True


def test_predict_likely_non_buyer():
    session = {**EXAMPLE, "PageValues": 0.0, "ExitRates": 0.1, "Month": "Feb"}

    response = client.post("/predict", json=session)

    assert response.json()["will_purchase"] is False


def test_predict_rejects_invalid_month():
    session = {**EXAMPLE, "Month": "Nov2"}

    response = client.post("/predict", json=session)

    assert response.status_code == 422


def test_predict_rejects_missing_field():
    session = {**EXAMPLE}
    del session["PageValues"]

    response = client.post("/predict", json=session)

    assert response.status_code == 422
