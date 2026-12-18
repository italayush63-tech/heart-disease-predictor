# Heart Disease Predictor

A machine learning web app that predicts the risk of heart disease from patient health data.

**Live demo:** https://heart-disease-predictor-ayush.streamlit.app/

## Features
- Takes 11 clinical inputs (age, cholesterol, chest pain type, etc.)
- Predicts High or Low risk instantly
- Trained on 5 models; Logistic Regression was chosen (87.5% accuracy)

## Tech Stack
Python, Pandas, Scikit-learn, Streamlit

## Model Comparison
| Model | Accuracy | F1 Score |
|---|---|---|
| Logistic Regression | 0.875 | 0.8878 |
| KNN | 0.8859 | 0.8986 |
| Naive Bayes | 0.8696 | 0.8788 |
| Decision Tree | 0.7554 | 0.7668 |
| SVM (RBF) | 0.8641 | 0.8804 |

## Run Locally
    pip install -r requirements.txt
    python -m streamlit run app.py

## Disclaimer
Educational project only. Not a medical diagnosis tool.

## Author
Ayush Ital
