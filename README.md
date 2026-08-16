Customer Churn Prediction

Project Overview

This project uses machine learning to predict whether a telecom customer is likely to churn.

The project was developed as part of a Machine Learning Internship task.

Objective

The objective is to build a machine learning classification system that predicts customer churn based on customer demographic, service, contract, billing and spending information.

Dataset

The project uses the Telco Customer Churn dataset.

The target variable is:

- Churn

The main input features include:

- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure Months
- Phone Service
- Multiple Lines
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies
- Contract
- Paperless Billing
- Payment Method
- Monthly Charges
- Total Charges
- CLTV
- Average Monthly Spend

Data Preprocessing

The following preprocessing steps were performed:

1. Checked for missing values.
2. Checked for duplicate records.
3. Converted Total Charges to numeric format.
4. Handled categorical features using encoding.
5. Scaled numerical features where required.
6. Split the dataset into training and testing sets.

Feature Engineering

A new feature called `Average_Monthly_Spend` was created to represent the customer's average monthly spending.

Machine Learning Models

Three classification algorithms were compared:

- Logistic Regression
- Random Forest
- XGBoost

Model Comparison

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.27% | 64.46% | 57.22% | 60.62% | 0.8487 |
| Random Forest | 79.99% | 65.23% | 52.67% | 58.28% | 0.8403 |
| XGBoost | 78.78% | 61.90% | 52.14% | 56.60% | 0.8468 |
| Tuned XGBoost | **80.13%** | **65.88%** | 52.14% | 58.21% | **0.8545** |

Hyperparameter Tuning

XGBoost hyperparameters were optimized using GridSearchCV with 5-fold cross-validation.

The tuned XGBoost model achieved:

- Accuracy: 80.13%
- Precision: 65.88%
- Recall: 52.14%
- F1 Score: 58.21%
- ROC-AUC: 0.8545

The tuned XGBoost model achieved the highest ROC-AUC among the evaluated models and was selected as the final model.

Prediction API

A Flask REST API was created to serve predictions from the trained model.

Endpoint

`POST /predict`

Example Input

```json
{
    "Gender": "Male",
    "Senior Citizen": "No",
    "Partner": "Yes",
    "Dependents": "No",
    "Tenure Months": 12,
    "Phone Service": "Yes",
    "Multiple Lines": "No",
    "Internet Service": "Fiber optic",
    "Online Security": "No",
    "Online Backup": "Yes",
    "Device Protection": "No",
    "Tech Support": "No",
    "Streaming TV": "No",
    "Streaming Movies": "No",
    "Contract": "Month-to-month",
    "Paperless Billing": "Yes",
    "Payment Method": "Electronic check",
    "Monthly Charges": 70.0,
    "Total Charges": 840.0,
    "CLTV": 5000,
    "Average_Monthly_Spend": 70.0
}