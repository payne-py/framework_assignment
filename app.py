✅ PART 1: Data Loading and Basic Exploration (2-3 hrs)
1.1 Install required libraries
pip install pandas matplotlib seaborn streamlit wordcloud

1.2 Load and Explore the Data
import pandas as pd

# Load metadata.csv (adjust path if needed)
df = pd.read_csv('metadata.csv', low_memory=False)

# Basic info
print(df.shape)
print(df.info())
print(df.head())

1.3 Check for missing values
# Total missing per column
print(df.isnull().sum())

# Percentage of missing values
missing_percent = df.isnull().mean().round(4) * 100
print(missing_percent.sort_values(ascending=False))

✅ PART 2: Data Cleaning and Preparation (2–3 hrs)
2.1 Drop or fill missing values

Keep only necessary columns:

df = df[['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']]


Remove rows missing essential info:

df_clean = df.dropna(subset=['title', 'abstract', 'publish_time'])

2.2 Convert and create new columns
# Convert publish_time to datetime
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')

# Extract year
df_clean['year'] = df_clean['publish_time'].dt.year

# Abstract word count
df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(str(x).split()))

✅ PART 3: Data Analysis and Visualization (3–4 hrs)
3.1 Number of papers by year
year_counts = df_clean['year'].value_counts().sort_index()

import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values)
plt.title('Number of Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.tight_layout()
plt.show()

3.2 Top journals
top_journals = df_clean['journal'].value_counts().head(10)
top_journals.plot(kind='barh', title='Top 10 Journals Publishing COVID-19 Research')
plt.xlabel('Number of Papers')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

3.3 Word frequency in titles
from collections import Counter
import re

def clean_text(text):
    return re.sub(r'[^a-zA-Z ]', '', text).lower()

all_titles = df_clean['title'].dropna().apply(clean_text)
word_counts = Counter(" ".join(all_titles).split())
common_words = word_counts.most_common(20)

# Plot
words, counts = zip(*common_words)
plt.figure(figsize=(10,6))
plt.bar(words, counts)
plt.xticks(rotation=45)
plt.title('Most Common Words in Paper Titles')
plt.tight_layout()
plt.show()

3.4 Word cloud
from wordcloud import WordCloud

text = " ".join(df_clean['title'].dropna())
wc = WordCloud(width=800, height=400, background_color='white').generate(text)

plt.figure(figsize=(10,5))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.show()

✅ PART 4: Build a Streamlit App

Save the following code as app.py:

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load data
@st.cache
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    df = df[['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']]
    df.dropna(subset=['title', 'abstract', 'publish_time'], inplace=True)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))
    return df

df = load_data()

# App layout
st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers using the CORD-19 metadata.")

# Year filter
years = df['year'].dropna().unique()
year_range = st.slider("Select year range", int(min(years)), int(max(years)), (2020, 2021))
df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show dataset
st.subheader("Sample Data")
st.dataframe(df_filtered.head())

# Publication trend
st.subheader("Publications by Year")
pubs_by_year = df_filtered['year'].value_counts().sort_index()
st.bar_chart(pubs_by_year)

# Top journals
st.subheader("Top Journals")
top_journals = df_filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Word Cloud
st.subheader("Word Cloud of Titles")
text = " ".join(df_filtered['title'].dropna())
wc = WordCloud(width=800, height=400, background_color='white').generate(text)
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
st.pyplot(plt)