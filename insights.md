# 📊 Customer Churn Analysis – Key Insights

## 🧠 Overview

This analysis combines **logistic regression model interpretation** and **EDA visualizations** to identify the key factors influencing customer churn in a telecom dataset.

---

# 🔴 Key Drivers of Churn (High Risk Factors)

## 1. Fiber Optic Internet Users

* Customers using **Fiber Optic internet** show the highest likelihood of churn.
* This is the strongest positive predictor in the model.

**Insight:**

* Likely due to **higher pricing or service expectations not being met**.

---

## 2. High Monthly Charges

* Customers who churn tend to have **higher monthly charges**.
* Clear upward shift observed in boxplot.

**Insight:**

* Customers are **price-sensitive**, especially when value is not perceived.

---

## 3. Electronic Check Payment Method

* Customers using **electronic check** have significantly higher churn.

**Insight:**

* Indicates **low commitment / lack of auto-payment setup**.

---

## 4. Short Tenure Customers

* Majority of churn occurs at **low tenure values**.

**Insight:**

* Customers are most vulnerable **early in their lifecycle**.

---

## 5. Streaming Services Users

* Customers with **Streaming TV / Movies** show higher churn.

**Insight:**

* These users may be:

  * Comparing alternatives
  * More price-sensitive
  * Expecting better bundled value

---

## 6. Paperless Billing

* Customers with paperless billing show higher churn tendency.

**Insight:**

* Typically **digital-first users**, possibly less loyal.

---

# 🟢 Key Retention Factors (Low Churn Risk)

## 1. Long-Term Contracts (Most Important)

* **Two-year contracts** → Strongest negative churn predictor
* **One-year contracts** → Also significantly reduce churn

**Insight:**

* Contract commitment is the **biggest retention driver**.

---

## 2. Longer Tenure

* Customers with higher tenure are **less likely to churn**.

**Insight:**

* Loyalty increases over time → **early retention is critical**

---

## 3. Online Security & Tech Support

* Customers with:

  * Online Security
  * Tech Support
    show lower churn rates.

**Insight:**

* Value-added services improve **customer satisfaction and stickiness**.

---

## 4. Customers with Dependents

* Customers with dependents churn less.

**Insight:**

* Likely more stable and **long-term oriented customers**

---

## 5. Higher Average Charges (Model Insight)

* AvgCharges appears as the **most important feature** in the model.

**Important Note:**

* Its effect is not clearly visible in EDA plots.
* Likely influenced by **interactions with tenure and total charges**.

---

# ⚖️ Combined Behavioral Insight

Customers most likely to churn:

* Fiber optic users
* High monthly charges
* Electronic check payment
* Short tenure
* No support/security services

Customers least likely to churn:

* Long-term contracts
* High tenure
* Use support/security services
* Have dependents

---

# 💼 Business Recommendations

## 1. Promote Long-Term Contracts

* Offer discounts or incentives for **1-year and 2-year plans**

---

## 2. Improve Fiber Optic Experience

* Investigate:

  * Pricing issues
  * Service quality
  * Customer expectations

---

## 3. Encourage Auto-Pay Adoption

* Push users from **electronic check → auto-payment methods**

---

## 4. Early Customer Retention Programs

* Target customers in **first few months**
* Provide onboarding support / offers

---

## 5. Bundle Value-Added Services

* Promote:

  * Tech support
  * Online security

→ These reduce churn significantly

---

# 🚀 Final Conclusion

* **Contract type, tenure, and service quality** are the strongest drivers of churn.
* Pricing and payment behavior also play a significant role.
* Combining model insights with EDA provides a **holistic understanding of customer behavior**.

---