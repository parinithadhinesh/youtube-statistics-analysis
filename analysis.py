import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(
    "data/Global_YouTube_Statistics.csv",
    encoding='latin1'
)

# Top earning channels
top_earnings = df.sort_values(
    by='highest_yearly_earnings',
    ascending=False
).head(10)

# Create figure
plt.figure(figsize=(12,6))

# Bar plot
sns.barplot(
    x='highest_yearly_earnings',
    y='Youtuber',
    data=top_earnings
)

# Title
plt.title("Top 10 Channels by Highest Yearly Earnings")

# Labels
plt.xlabel("Highest Yearly Earnings")
plt.ylabel("YouTuber")

# Save chart
plt.savefig("visuals/top_earnings.png")

# Show chart
plt.show()