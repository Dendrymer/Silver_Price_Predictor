from fastapi import FastAPI
from app.models import PriceInput
from app.load_model import model

app = FastAPI(
    title="Silver Price Predictor",
    description="API do przewidywania ceny srebra na podstawie danych historycznych dostępnych na yahoo finance",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Silver Price Predictor API działa"}

@app.post("/predict")
def predict_price(data: PriceInput):
    X = [[
        data.Close,
        data.High,
        data.Low,
        data.Open,
        data.Volume
    ]]

    prediction = model.predict(X)[0]
    return {"predicted_future_price": prediction}

