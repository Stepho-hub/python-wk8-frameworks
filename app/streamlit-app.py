"""
CORD-19 Data Explorer (Streamlit App)
=====================================

Run this app with:
    streamlit run streamlit_app.py
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

# -------------------------------
# Load Data
# -------------------------------
st.title("CORD-19 Metadata Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# Detect CSV location
if os.path.exists('data/metadata_sample.csv'):
    csv_path = 'data/metadata_sample.csv'
elif os.path.exists('metadata_sample.csv'):
    csv_path = 'metadata_sample.csv'
else:
    st.error("metadata_sample.csv not found in script folder or 'data/' subfolder.")
    st.stop()

df = pd.read_csv(csv_path)

# -------------------------------
# Data Cleaning
# -------------------------------
df = df.dropna(subset=['title', 'publish_time'])
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['publish_time'])
df['year'] = df['publish_time'].dt.year
if 'abstract' in df.columns:
    df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(str(x).split()))

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")
min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.sidebar.slider("Select publication year range:", min_year, max_year, (min_year, max_year))

selected_journals = []
if 'journal' in df.columns:
    top_journals = df['journal'].value_counts().head(20).index.tolist()
    selected_journals = st.sidebar.multiselect("Filter by journal (top 20):", top_journals, default=top_journals)

# Apply filters
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
if selected_journals:
    filtered_df = filtered_df[filtered_df['journal'].isin(selected_journals)]

st.write(f"Showing {filtered_df.shape[0]} papers from {year_range[0]} to {year_range[1]}")

# -------------------------------
# Publications Over Time
# -------------------------------
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8,4))
ax.bar(year_counts.index, year_counts.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
st.pyplot(fig)

# -------------------------------
# Top Journals
# -------------------------------
if 'journal' in filtered_df.columns:
    st.subheader("Top Journals")
    top_journals_filtered = filtered_df['journal'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(8,4))
    sns.barplot(x=top_journals_filtered.values, y=top_journals_filtered.index, ax=ax)
    ax.set_xlabel("Number of Publications")
    ax.set_ylabel("Journal")
    st.pyplot(fig)

# -------------------------------
# Word Cloud of Titles
# -------------------------------
st.subheader("Word Cloud of Paper Titles")
text = ' '.join(str(title) for title in filtered_df['title'].dropna())
if text.strip():
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)
else:
    st.write("No titles available for word cloud.")

# -------------------------------
# Sample Data Table
# -------------------------------
st.subheader("Sample Papers")
st.dataframe(filtered_df[['title','journal','publish_time','abstract']].head(20))
