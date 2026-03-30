import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# =========================
# Load Dataset
# =========================
# Update path as needed
file_path = "netflix_titles.csv"
df = pd.read_csv(file_path)

# Basic cleanup
# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Extract year_added
df['year_added'] = df['date_added'].dt.year

# Split genres (listed_in)
df['genres'] = df['listed_in'].apply(lambda x: [g.strip() for g in str(x).split(',')])

# =========================
# EDA - Counts by Type
# =========================
type_counts = df['type'].value_counts()

plt.figure()
type_counts.plot(kind='bar')
plt.title('Count by Content Type')
plt.xlabel('Type')
plt.ylabel('Count')
plt.savefig('type_counts.png')
plt.close()

# =========================
# Year Trends
# =========================
year_trend = df['year_added'].value_counts().sort_index()

plt.figure()
year_trend.plot()
plt.title('Content Added Over Time')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.savefig('year_trend.png')
plt.close()

# =========================
# Top Genres
# =========================
from collections import Counter

all_genres = [genre for sublist in df['genres'] for genre in sublist]
genre_counts = Counter(all_genres)

top_genres = pd.DataFrame(genre_counts.most_common(10), columns=['Genre', 'Count'])

plt.figure()
sns.barplot(data=top_genres, x='Count', y='Genre')
plt.title('Top 10 Genres')
plt.savefig('top_genres.png')
plt.close()

# =========================
# Runtime Distribution
# =========================
# Extract numeric duration
def extract_duration(x):
    try:
        return int(str(x).split()[0])
    except:
        return None

df['duration_num'] = df['duration'].apply(extract_duration)

plt.figure()
df['duration_num'].dropna().hist(bins=30)
plt.title('Runtime Distribution')
plt.xlabel('Duration')
plt.ylabel('Frequency')
plt.savefig('runtime_distribution.png')
plt.close()

# =========================
# Top 10 Years
# =========================
top_years = df['year_added'].value_counts().head(10)

plt.figure()
top_years.plot(kind='bar')
plt.title('Top 10 Years with Most Content Added')
plt.xlabel('Year')
plt.ylabel('Count')
plt.savefig('top_years.png')
plt.close()

# =========================
# Summary Report
# =========================
summary = {
    "Total Titles": len(df),
    "Total Movies": len(df[df['type'] == 'Movie']),
    "Total TV Shows": len(df[df['type'] == 'TV Show']),
    "Most Common Genre": top_genres.iloc[0]['Genre'],
    "Year with Most Additions": year_trend.idxmax()
}

# Save summary to text file
with open("summary_report.txt", "w") as f:
    for k, v in summary.items():
        f.write(f"{k}: {v}\n")

print("EDA completed. Plots and summary saved.")
