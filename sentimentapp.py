import streamlit as st
import joblib
import re

st.set_page_config(
    page_title="Customer Sentiment Analysis",
    layout="wide"
)

st.title("Customer Review Sentiment Analysis")
st.write("Analyze customer reviews using NLP and machine learning.")

model = joblib.load("sentiment_model.pkl")

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = text.replace("n't", " not")
    text = re.sub(r"[^a-z\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

review = st.text_area(
    "Enter a customer review",
    height=150
)

if st.button("Analyze Sentiment"):
    cleaned = clean_text(review)

    if not cleaned:
        st.warning("Please enter a valid review.")
    else:
        sentiment = model.predict([cleaned])[0]

        st.subheader("Prediction Result")

        if sentiment == "Positive":
            st.success("Positive sentiment")
        elif sentiment == "Negative":
            st.error("Negative sentiment")
        else:
            st.info("Neutral sentiment")

        st.write("Cleaned review:", cleaned)
