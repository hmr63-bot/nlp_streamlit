import streamlit as st
from nltk import download
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re

download('wordnet', quiet=True)
download('omw-1.4', quiet=True)

st.title("NLP Sentiment Analyzer")
st.subheader("Analyze the sentiment of your text")

text_input = st.text_area("Enter text here:", height=200)

if st.button("Analyze"):
    text = text_input

    text = re.sub(r"[^A-Za-z0-9]", " ", text)
    text = re.sub(r"\s", " ", text)
    text = re.sub(r"http\S+", " link ", text)
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)
    text = text.split()

    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = " ".join(lemmatized_words)

    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity
    result = sentiment_score

    if result > 0:
        custom_emoji = ':blush:'
        st.success('Happy : {}'.format(custom_emoji))
    elif result < 0:
        custom_emoji = ':disappointed:'
        st.warning('Sad : {}'.format(custom_emoji))
    else:
        custom_emoji = ':confused:'
        st.info('Confused : {}'.format(custom_emoji))

    st.success("Polarity Score is: {}".format(result))
