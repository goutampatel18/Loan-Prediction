# Loan Prediction Model

## Overview
This project is a machine learning-based loan approval prediction system. It uses multiple models to predict whether a loan application is likely to be approved or rejected based on various features of the applicant's profile.

![alt text](image.png)

## Final Model Choice
- **Model:** XGBoost with Class Weighting
- **Accuracy:** 95.12%
- **Precision:** 96.25%
- **Recall:** 96.25%
- **F1 Score:** 96.25%

The XGBoost model with class weighting was selected as the final model due to its superior performance in accuracy, precision, recall, and F1 score compared to other models like Logistic Regression, Decision Tree, Random Forest, SVM, Gradient Boosting, and standard XGBoost.

## Features Used
The following features were used for model training:
- **Married** (Yes/No)
- **Dependents** (0, 1, 2, or 3+)
- **Education** (Graduate/Not Graduate)
- **Credit History** (Good/Bad)
- **Applicant Income**
- **Loan Amount**
- **CIBIL Score**

Note: **Area** (Rural, Semi-Urban, Urban) was collected but not used in the final prediction model.

## Model Training and Evaluation
- **Data Preprocessing:** Applied standard scaling for numerical features using `StandardScaler`.
- **Class Balancing:** Implemented class weighting to handle the imbalance in the dataset.
- **Hyperparameter Tuning:** Used GridSearchCV for optimal parameter selection.
- **Evaluation Metrics:** Accuracy, Precision, Recall, and F1 Score were used to assess model performance.


## How to Run the Project
1. Install required packages:
    ```bash
    pip install -r requirements.txt
    ```
2. Start the Flask server:
    ```bash
    python application.py
    ```
3. Access the application at `http://localhost:5000`
4. Enter your details and get the loan prediction result.

## Conclusion
This project provides a reliable loan prediction system using XGBoost with class weighting, achieving high accuracy and balanced performance across all evaluation metrics. The model can assist financial institutions in making informed loan approval decisions.

