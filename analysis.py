
# analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv("metadata.csv")

# Show basic info
print("Shape:", df.shape)
print(df.info())
print("\nMissing values:\n", df.isnull().sum().head(20))

# --- Data Cleaning ---
# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

# Drop rows with missing title or journal
df = df.dropna(subset=["title", "journal"])

# Add word count column for abstracts
df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

# --- Analysis ---
# Papers per year
year_counts = df["year"].value_counts().sort_index()

plt.figure(figsize=(8,5))
year_counts.plot(kind="bar")
plt.title("Number of Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("publications_by_year.png")
plt.show()

# Top 10 journals
top_journals = df["journal"].value_counts().head(10)

plt.figure(figsize=(8,5))
sns.barplot(x=top_journals.values, y=top_journals.index)
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("top_journals.png")
plt.show()

# Word cloud of paper titles
text = " ".join(df["title"].dropna().tolist())
wc = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.figure(figsize=(10,6))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.tight_layout()
plt.savefig("wordcloud_titles.png")
plt.show()

