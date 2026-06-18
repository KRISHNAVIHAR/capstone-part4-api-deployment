# Customer Churn Prediction API

## Project Overview

This project deploys the Customer Churn Prediction Model developed in Part-3 as a production-ready REST API using FastAPI.

The API enables customer retention teams and CRM systems to:

* Predict churn risk for an individual customer
* Predict churn risk for multiple customers in batch
* Monitor API health
* Access model metadata
* Receive risk-level explanations for churn predictions

The deployed model is a Logistic Regression pipeline trained on customer transaction history, engagement behavior, website activity, support interactions, and marketing engagement data.

---

## Author

Venkata Krishna Vihar Munukutla

Masai School Capstone Project

D2C Customer Churn Intelligence & Retention System

---

## Project Structure

```text
Part-4/
│
├── app/
│   └── main.py
│
├── model/
│   └── model.pkl
│
├── tests/
│   └── test_api.py
│
├── monitoring_plan.md
├── responsible_use.md
├── sample_request.json
├── requirements.txt
└── README.md
```

---

## Model Information

| Item                 | Value                 |
| -------------------- | --------------------- |
| Model                | Logistic Regression   |
| Problem Type         | Binary Classification |
| Target Variable      | churn_next_60d        |
| Features Used        | 25                    |
| ROC-AUC Score        | 0.8848                |
| Deployment Framework | FastAPI               |
| Serialization Format | Joblib (.pkl)         |

---

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

API Base URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### 1. Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

Purpose:

* Verify API availability
* Support monitoring and uptime checks

---

### 2. Model Information

```http
GET /model_info
```

Response:

```json
{
  "model_name": "Logistic Regression",
  "roc_auc": 0.8848,
  "features": 25,
  "version": "1.0"
}
```

Purpose:

* View deployed model metadata
* Verify model version

---

### 3. Single Customer Prediction

```http
POST /predict
```

Returns:

```json
{
  "churn_probability": 0.78,
  "predicted_class": 1,
  "risk_level": "High",
  "risk_explanation": "High purchase recency, low website activity."
}
```

Where:

| Value | Meaning                  |
| ----- | ------------------------ |
| 0     | Customer likely to stay  |
| 1     | Customer likely to churn |

Risk Levels:

* Low
* Medium
* High

---

### 4. Batch Prediction

```http
POST /batch_predict
```

Accepts multiple customer records and returns predictions for each customer.

Example Response:

```json
{
  "predictions": [
    {
      "churn_probability": 0.78,
      "predicted_class": 1,
      "risk_level": "High"
    }
  ]
}
```

---

## Input Features

### Customer Attributes

* city_tier
* age_group
* acquisition_channel
* loyalty_tier
* preferred_category
* marketing_consent

### Purchase Behavior

* recency_days
* frequency_180d
* monetary_180d
* return_rate_180d
* avg_discount_pct_180d
* avg_rating_180d
* category_diversity_180d

### Support Metrics

* ticket_count_90d
* negative_ticket_rate_90d
* avg_resolution_hours_90d

### Customer Lifecycle

* days_since_signup

### Website Activity

* sessions_30d
* product_views_30d
* cart_adds_30d
* wishlist_adds_30d
* abandoned_carts_30d

### Marketing Engagement

* email_opens_30d
* campaign_clicks_30d
* last_visit_days_ago

---

## Input Validation

Input validation is implemented using Pydantic.

Examples of enforced validation:

* Non-negative recency values
* Non-negative monetary values
* Valid rating range (0–5)
* Required fields enforcement

Invalid requests automatically return HTTP 422 validation errors.

---

## Testing

Run API tests:

```bash
pytest
```

Included Test Cases:

1. Health Endpoint Test
2. Model Information Endpoint Test
3. Prediction Endpoint Test
4. Invalid Payload Validation Test

Expected Result:

```text
4 passed
```

---

## Sample Request

A sample request payload is provided in:

```text
sample_request.json
```

This file can be used directly in Swagger UI or Postman.

---

## Monitoring

Refer to:

```text
monitoring_plan.md
```

Monitoring covers:

* Data drift detection
* Prediction distribution monitoring
* Business KPI tracking
* API reliability monitoring
* Retraining triggers

---

## Responsible Use

Refer to:

```text
responsible_use.md
```

The responsible-use document provides:

* Intended use cases
* Human oversight recommendations
* Ethical considerations
* Fairness considerations
* Data privacy guidelines
* Model limitations

---

## Notes

* The API loads the exact model developed in Part-3.
* The preprocessing pipeline is embedded within the model artifact.
* Input validation is enforced through Pydantic schemas.
* Predictions are intended to support customer retention decisions and should not replace human judgment.
* Regular monitoring and retraining are recommended to maintain model performance.

---

## Conclusion

This API operationalizes the Customer Churn Prediction Model by providing scalable, validated, and documented prediction services that can be integrated into CRM systems and customer retention workflows.
