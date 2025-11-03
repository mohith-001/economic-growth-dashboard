import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv('cleaned_econ_employ.csv')

# ---- Basic info ----
print("Data shape:", df.shape)
print("Columns:", df.columns)
print(df.describe())

# ---- 1. Scatter plot: GDP growth vs Employment rate ----
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='GDP_growth', y='Employment_rate', alpha=0.6)
plt.title('GDP Growth vs Employment Rate (All Countries)')
plt.xlabel('GDP Growth (%)')
plt.ylabel('Employment Rate (%)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()

# ---- 2. Time series for a sample country ----
country = 'India'  # you can change this
sub = df[df['Country'] == country]

plt.figure(figsize=(10, 6))
plt.plot(sub['Year'], sub['GDP_growth'], label='GDP Growth (%)')
plt.plot(sub['Year'], sub['Employment_rate'], label='Employment Rate (%)')
plt.title(f'{country} — GDP Growth and Employment Rate Over Time')
plt.xlabel('Year')
plt.ylabel('Percentage')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()

# ---- 3. Correlation heatmap ----
plt.figure(figsize=(5, 4))
corr = df[['GDP_growth', 'Employment_rate']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Between GDP Growth and Employment Rate')
plt.show()
