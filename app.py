# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df

df = load_data()

# Sidebar
year_range = st.slider("Select Year Range", 2015, 2025, (2019, 2021))

filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.write(f"Showing {len(filtered)} papers between {year_range[0]} and {year_range[1]}")

# Publications by Year
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
top_journals = filtered["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
ax.set_title("Top Journals")
st.pyplot(fig)

# Word cloud
text = " ".join(filtered["title"].dropna().tolist())
if text:
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    fig, ax = plt.subplots(figsize=(10,6))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)

# Show sample data
st.subheader("Sample Data")
st.write(filtered[["title", "authors", "journal", "year"]].head(20))


