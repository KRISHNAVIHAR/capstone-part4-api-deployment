from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_model_info():
    response = client.get("/model_info")
    assert response.status_code == 200


def test_predict():
    payload = {
        "city_tier": "Tier 1",
        "age_group": "25-34",
        "acquisition_channel": "Instagram",
        "loyalty_tier": "Silver",
        "preferred_category": "Skin Care",
        "marketing_consent": "Yes",
        "recency_days": 30,
        "frequency_180d": 3,
        "monetary_180d": 1500,
        "return_rate_180d": 0.05,
        "avg_discount_pct_180d": 15,
        "avg_rating_180d": 4.2,
        "category_diversity_180d": 2,
        "ticket_count_90d": 1,
        "negative_ticket_rate_90d": 0.0,
        "avg_resolution_hours_90d": 12,
        "days_since_signup": 500,
        "sessions_30d": 10,
        "product_views_30d": 20,
        "cart_adds_30d": 2,
        "wishlist_adds_30d": 1,
        "abandoned_carts_30d": 0,
        "email_opens_30d": 5,
        "campaign_clicks_30d": 2,
        "last_visit_days_ago": 5
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200


def test_invalid_payload():
    response = client.post("/predict", json={})

    assert response.status_code == 422