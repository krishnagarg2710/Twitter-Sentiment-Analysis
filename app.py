
import streamlit as st
import joblib
import re

# Load saved models
model = joblib.load("sentiment_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# Text cleaning
def clean_text(text):

    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'#', '', text)
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    text = re.sub(r'\s+', ' ', text).strip()

    return text

# Prediction function
def predict_sentiment(tweet):

    cleaned = clean_text(tweet)
    vector = tfidf.transform([cleaned])
    prediction = model.predict(vector)[0]

    labels = {
        0: "Negative",
        1: "Neutral",
        2: "Positive"
    }

    return labels[prediction]

# Streamlit interface
st.set_page_config(
    page_title="Twitter Sentiment Analysis",
    page_icon="📊"
)

st.title("Twitter Sentiment Analysis")
st.write("Analyze the sentiment of any tweet using Machine Learning.")

tweet = st.text_area(
    "Enter your tweet:",
    placeholder="Type your tweet here..."
)

if st.button("Analyze Sentiment"):

    if tweet.strip():

        result = predict_sentiment(tweet)

        st.subheader("Prediction Result")

        if result == "Positive":
            st.success("Positive Sentiment 😊")

        elif result == "Negative":
            st.error("Negative Sentiment 😞")

        else:
            st.info("Neutral Sentiment 😐")

    else:
        st.warning("Please enter a tweet first.")
