import streamlit as st
import pandas as pd

st.title("Sentiment vs Trader Behavior Dashboard")

df = pd.read_csv("Data/final_merged.csv")

sentiment = st.selectbox("Select Sentiment", df["sentiment_type"].unique())

filtered = df[df["sentiment_type"] == sentiment]

st.metric("Avg PnL", round(filtered["Closed PnL"].mean(), 2))
st.metric("Avg Trade Size", round(filtered["Size USD"].mean(), 2))

st.bar_chart(
    filtered.groupby("Side").size()
)