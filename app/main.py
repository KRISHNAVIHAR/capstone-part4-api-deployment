from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List
import pandas as pd
import joblib

app = FastAPI(title="Customer Churn Prediction API")

# Load trained model
model = joblib.load("model/model.pkl")


class CustomerData(BaseModel):

    city_tier: str
    age_group: str
    acquisition_channel: str
    loyalty_tier: str
    preferred_category: str
    marketing_consent: str

    recency_days: int = Field(..., ge=0)
    frequency_180d: int = Field(..., ge=0)
    monetary_180d: float = Field(..., ge=0)

    return_rate_180d: float = Field(..., ge=0)
    avg_discount_pct_180d: float = Field(..., ge=0)
    avg_rating_180d: float = Field(..., ge=0, le=5)

    category_diversity_180d: int = Field(..., ge=0)
    ticket_count_90d: int = Field(..., ge=0)

    negative_ticket_rate_90d: float = Field(..., ge=0)
    avg_resolution_hours_90d: float = Field(..., ge=0)

    days_since_signup: int = Field(..., ge=0)
    sessions_30d: int = Field(..., ge=0)
    product_views_30d: int = Field(..., ge=0)

    cart_adds_30d: int = Field(..., ge=0)
    wishlist_adds_30d: int = Field(..., ge=0)
    abandoned_carts_30d: int = Field(..., ge=0)

    email_opens_30d: int = Field(..., ge=0)
    campaign_clicks_30d: int = Field(..., ge=0)
    last_visit_days_ago: int = Field(..., ge=0)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/model_info")
def model_info():
    return {
        "model_name": "Logistic Regression",
        "roc_auc": 0.8848,
        "features": 25,
        "version": "1.0"
    }


def generate_risk_explanation(customer):

    reasons = []

    if customer.recency_days > 90:
        reasons.append("high purchase recency")

    if customer.last_visit_days_ago > 20:
        reasons.append("low recent engagement")

    if customer.sessions_30d < 5:
        reasons.append("low website activity")

    if customer.ticket_count_90d > 2:
        reasons.append("multiple support tickets")

    if customer.negative_ticket_rate_90d > 0.5:
        reasons.append("negative support experience")

    if len(reasons) == 0:
        return "Customer shows healthy engagement and purchase behavior."

    return ", ".join(reasons).capitalize() + "."


@app.post("/predict")
def predict(customer: CustomerData):

    data = pd.DataFrame([customer.model_dump()])

    probability = float(model.predict_proba(data)[0][1])

    prediction = int(model.predict(data)[0])

    if probability >= 0.70:
        risk_level = "High"
    elif probability >= 0.40:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "churn_probability": round(probability, 4),
        "predicted_class": prediction,
        "risk_level": risk_level,
        "risk_explanation": generate_risk_explanation(customer)
    }


@app.post("/batch_predict")
def batch_predict(customers: List[CustomerData]):

    results = []

    for customer in customers:

        data = pd.DataFrame([customer.model_dump()])

        probability = float(model.predict_proba(data)[0][1])

        prediction = int(model.predict(data)[0])

        if probability >= 0.70:
            risk_level = "High"
        elif probability >= 0.40:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        results.append({
            "churn_probability": round(probability, 4),
            "predicted_class": prediction,
            "risk_level": risk_level,
            "risk_explanation": generate_risk_explanation(customer)
        })

    return {"predictions": results}