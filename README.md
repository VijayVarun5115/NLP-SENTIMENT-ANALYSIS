# NLP-SENTIMENT-ANALYSIS
NLP Project Description: Customer Review Sentiment Analysis An end-to-end Natural Language Processing (NLP) application that classifies e-commerce customer reviews into Negative (1–2 stars), Neutral (3 stars), and Positive (4–5 stars) sentiment.

# Customer Review Sentiment Analysis

## Project Overview

This project uses Natural Language Processing (NLP)
and Machine Learning to analyze customer reviews
and classify them into three sentiment categories:

- Positive
- Negative
- Neutral

The project uses customer product reviews and
rating-based sentiment labels.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK concepts / NLP preprocessing
- Scikit-learn
- TF-IDF Vectorization
- Linear Support Vector Machine (Linear SVM)
- Streamlit
- Joblib

## Machine Learning Workflow

1. Dataset Loading
2. Data Cleaning
3. Exploratory Data Analysis
4. Text Preprocessing
5. Sentiment Label Creation
6. Train-Test Splitting
7. TF-IDF Vectorization
8. Model Training
9. Model Comparison
10. Model Evaluation
11. Model Saving
12. Streamlit Deployment

## Algorithms Compared

- Multinomial Naive Bayes
- Logistic Regression
- Linear SVM

The best model is selected using macro F1 score.

## Project Structure

sentiment-analysis-nlp/
|
|-- SENTIMENT_ANALYSIS_NLP.ipynb
|-- sentimentapp.py
|-- sentiment_model.pkl
|-- requirements.txt
|-- README.md

## How to Run Locally

Install dependencies:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run sentimentapp.py

## Application Features

- Enter customer reviews
- Clean review text
- Predict customer sentiment
- Display Positive, Negative or Neutral results

## Author

Y.Vijay Varun
