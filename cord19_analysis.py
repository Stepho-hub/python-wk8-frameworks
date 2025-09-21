"""
CORD-19 Metadata Sample Analysis
================================

This script follows the assignment workflow:

1. Data Loading & Exploration
2. Data Cleaning & Preparation
3. Data Analysis & Visualization

Dataset: metadata.csv (place in `data/` folder)
"""

# -------------------------------
# Part 1: Data Loading & Exploration
# -------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv('data/metadata_sample.csv')
print('Dataset shape:', df.shape)
print(df.head())

# Basic exploration
print("\nDataFrame Info:")
print(df.info())

print("\nMissing values per column:")
print(df.isnull().sum().sort_values(ascending=False).head(15))

# Basic statistics (numerical only)
print("\nNumerical statistics:")
print(df.describe().transpose())


# -------------------------------
# Part 2: Data Cleaning & Preparation
# -------------------------------

# Drop rows missing critical info
df = df.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['publish_time'])

# Extract year for analysis
df['year'] = df['publish_time'].dt.year

# Add abstract word count if abstract exists
if 'abstract' in df.columns:
    df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(str(x).split()))

print("\nCleaned dataset shape:", df.shape)
print(df.head())


# -------------------------------
# Part 3: Data Analysis & Visualization
# -------------------------------

# Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Count')
plt.show()

# Top journals (if column exists)
if 'journal' in df.columns:
    top_journals = df['journal'].value_counts().head(10)
    plt.figure(figsize=(8,5))
    sns.barplot(x=top_journals.values, y=top_journals.index)
    plt.title('Top Journals')
    plt.xlabel('Count')
    plt.ylabel('Journal')
    plt.show()
else:
    print("Column 'journal' not found in dataset.")

# Word cloud of paper titles
text = ' '.join(str(title) for title in df['title'].dropna())
if text.strip():
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(10,5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word Cloud of Titles')
    plt.show()
else:
    print("No titles available for word cloud.")

# Paper counts by source (if column exists)
if 'source_x' in df.columns:
    source_counts = df['source_x'].value_counts().head(10)
    plt.figure(figsize=(8,5))
    sns.barplot(x=source_counts.values, y=source_counts.index)
    plt.title('Top Sources of Papers')
    plt.xlabel('Count')
    plt.ylabel('Source')
    plt.show()
else:
    print("Column 'source_x' not found in dataset.")
