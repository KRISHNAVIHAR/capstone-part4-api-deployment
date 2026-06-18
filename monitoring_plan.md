# Monitoring Plan

## Objective

The Customer Churn Prediction API will be monitored to ensure model quality, business relevance, and operational reliability after deployment.

---

## 1. Data Drift Monitoring

### Purpose

Detect changes in customer behavior patterns compared to the training dataset.

### Features to Monitor

* recency_days
* frequency_180d
* monetary_180d
* sessions_30d
* last_visit_days_ago

### Action

Trigger investigation if feature distributions significantly differ from training data distributions.

---

## 2. Prediction Distribution Monitoring

### Purpose

Ensure prediction outputs remain stable and meaningful over time.

### Metrics to Track

* Percentage of customers predicted as churn
* Average churn probability
* Percentage of High-Risk customers
* Percentage of Medium-Risk customers
* Percentage of Low-Risk customers

### Action

Investigate sudden changes in prediction patterns, which may indicate data quality issues or model drift.

---

## 3. Business Outcome Monitoring

### Purpose

Measure whether the model is generating business value.

### Metrics to Track

* Actual customer churn rate
* Retention campaign success rate
* Customer reactivation rate
* Revenue retained through interventions
* Churn reduction percentage

### Action

Compare predicted churn risk against actual customer outcomes and evaluate retention effectiveness.

---

## 4. API Reliability Monitoring

### Purpose

Ensure the prediction service remains available and reliable.

### Metrics to Track

* API uptime
* Request volume
* Average response latency
* Failed request count
* Validation error count
* Server error rate

### Action

Generate alerts if failure rates or latency exceed acceptable thresholds.

---

## 5. Retraining Triggers

The model should be reviewed and potentially retrained when:

* ROC-AUC decreases significantly from baseline performance.
* Data drift is detected in key customer features.
* Business performance metrics deteriorate.
* Customer behavior patterns change substantially.
* Retention campaign effectiveness declines.

### Recommended Review Frequency

Monthly model performance review with quarterly retraining assessment.

---

## Conclusion

Continuous monitoring of data quality, prediction behavior, business outcomes, and API reliability will help maintain the effectiveness and trustworthiness of the churn prediction system in production.
