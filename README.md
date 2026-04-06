# 📊 Customer Churn Prediction — End-to-End ML System

A production-style machine learning system to **predict customer churn in a telecom business**, combining data analysis, model optimization, and deployment using **Streamlit**.

---

## 🚀 Overview

Customer churn is a critical problem in subscription-based businesses, directly impacting revenue and growth.

It goes beyond prediction to answer key business questions:

- Which customers are likely to leave?  
- Why are they leaving?  
- What actions can reduce churn?  

The solution is based on integrating **predictive modeling, behavioral insights, and a deployable application**.

---

## 🧠 What This Project Does

- 🔍 Estimates churn probability for each customer  
- 🎯 Identifies high-risk customers early  
- 📊 Uncovers key drivers behind churn  
- 🌐 Provides real-time predictions using a Streamlit app  

---

## 🏗️ System Design

```
        Raw Customer Data
                ↓
        Data Cleaning & Validation
                ↓
        Feature Engineering (Behavior + Value Signals)
                ↓
        Preprocessing (Scaling + Encoding)
                ↓
        Machine Learning Model
                ↓
        Threshold Optimization
                ↓
        Streamlit-Based Prediction App
```

The system is built using a **modular pipeline architecture**, making it reusable

---

## ⚙️ Machine Learning Approach

### 🔹 Data Processing

- Cleaned and standardized raw telecom data  
- Handled missing and inconsistent values  
- Converted churn labels into numerical format  
- Ensured data consistency for modeling  

---

### 🔹 Feature Engineering

- Derived **Average Monthly Spend (AvgCharges)** from total charges and tenure to normalize customer spending across different lifecycle stages  
- Created **Number of Services (NumServices)** by aggregating active services to capture customer engagement and product adoption  
- Transformed raw variables into **behavioral features** that better represent customer value and usage patterns  
- Enhanced the model’s ability to distinguish between **low-engagement and high-value customers**, improving churn prediction performance  

---

### 🔹 Model Choice

- **Algorithm:** Logistic Regression (ElasticNet)

- Selected for its **interpretability**, enabling clear understanding of feature impact on churn  
- Incorporates **regularization (ElasticNet)** to handle multicollinearity and reduce overfitting  
- Provides a strong and reliable baseline for **structured/tabular datasets**  

---

### 🔹 Threshold Optimization (Key Highlight 🔥)

- Tuned the decision threshold from the default **0.5** to **~0.40** based on model performance  
- Improved **recall**, enabling better identification of potential churners  
- Aligned model predictions with **business objectives**, prioritizing early risk detection  

Demonstrating practical ML approach where evaluation is based on **business impact rather than default metrics**.

---

## 📊 Insights & Findings

### 🔴 High-Risk Customers

Customers more likely to churn:

- Use premium internet services  
- Have higher monthly charges  
- Prefer non-automated payment methods  
- Are early in their lifecycle  

---

### 🟢 Low-Risk Customers

Customers less likely to churn:

- Opt for long-term contracts  
- Have longer tenure  
- Use support and security services  

---

### 💡 Key Takeaway

Churn is influenced by a combination of:

- Pricing sensitivity  
- Customer commitment  
- Perceived service value  

---

## 🌐 Streamlit Application

A lightweight application built with **Streamlit** enables real-time predictions.

### Features

- Input customer details through a simple UI  
- Display churn probability  
- Classify customers into risk levels (Low / Medium / High)  
- Provide clear prediction output  

---

## 📈 Model Evaluation

The model is evaluated using:

- Precision, Recall, F1-score  
- ROC-AUC and PR-AUC  
- Threshold-based performance analysis  

Special emphasis is placed on **recall**, ensuring high-risk customers are not missed.

---

## 💼 Business Impact

This system helps organizations:

- 🎯 Identify at-risk customers early  
- 💰 Reduce churn-related revenue loss  
- 📈 Improve retention strategies  
- 🧠 Gain deeper insights into customer behavior  
