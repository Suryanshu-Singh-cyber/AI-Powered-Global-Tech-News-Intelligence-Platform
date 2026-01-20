import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI News Intelligence",
    layout="wide",
    page_icon="🧠"
)

st.title("🧠 AI-Powered News Intelligence Dashboard")

df = pd.read_csv("data/news.csv")

# Sidebar filter
st.sidebar.header("Filters")
sentiments = st.sidebar.multiselect(
    "Select Sentiment",
    df["Sentiment"].unique(),
    default=df["Sentiment"].unique()
)

df = df[df["Sentiment"].isin(sentiments)]

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Articles", len(df))
col2.metric("Positive", (df["Sentiment"] == "Positive").sum())
col3.metric("Negative", (df["Sentiment"] == "Negative").sum())

st.subheader("Latest News")
st.dataframe(df[["Title", "Sentiment", "Cluster"]])

st.subheader("Sentiment Distribution")
fig, ax = plt.subplots()
df["Sentiment"].value_counts().plot(kind="bar", ax=ax)
st.pyplot(fig)
