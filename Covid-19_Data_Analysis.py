# =========================================================
# PROJECT: COVID-19 Data Analysis (Snapshot Version)
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# =========================================================
# 1️⃣ Load Dataset
# =========================================================
df = pd.read_csv("country_wise_latest.csv", encoding="latin1")
print("✅ Dataset Loaded Successfully!\n")

print("Columns in the dataset:")
print(df.columns)

# =========================================================
# 2️⃣ Clean Data
# =========================================================
# Standardize column names
df.columns = [c.strip().lower().replace(" ", "_").replace("/", "_") for c in df.columns]

# Display first few rows
print("\nPreview of Data:")
print(df.head())

# Check for missing values
print("\nMissing values per column:")
print(df.isna().sum())

# =========================================================
# 3️⃣ Basic Stats
# =========================================================
print("\nSummary Statistics:")
print(df.describe())

# =========================================================
# 4️⃣ Top 10 Countries by Confirmed Cases
# =========================================================
top10_confirmed = df.sort_values(by='confirmed', ascending=False).head(10)
print("\nTop 10 countries by confirmed cases:")
print(top10_confirmed[['country_region', 'confirmed', 'deaths', 'recovered']])

plt.figure(figsize=(10,6))
sns.barplot(x='confirmed', y='country_region', data=top10_confirmed, palette='Blues_d')
plt.title('Top 10 Countries by Confirmed COVID-19 Cases')
plt.xlabel('Total Confirmed Cases')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

# =========================================================
# 5️⃣ Top 10 Countries by Deaths
# =========================================================
top10_deaths = df.sort_values(by='deaths', ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(x='deaths', y='country_region', data=top10_deaths, palette='Reds_d')
plt.title('Top 10 Countries by COVID-19 Deaths')
plt.xlabel('Total Deaths')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

# =========================================================
# 6️⃣ Scatter Plots: Confirmed vs Deaths / Recovered
# =========================================================
plt.figure(figsize=(8,6))
sns.scatterplot(x='confirmed', y='deaths', data=df)
plt.title('Confirmed vs Deaths (Log Scale)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Confirmed Cases (log)')
plt.ylabel('Deaths (log)')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
sns.scatterplot(x='confirmed', y='recovered', data=df)
plt.title('Confirmed vs Recovered (Log Scale)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Confirmed Cases (log)')
plt.ylabel('Recovered (log)')
plt.tight_layout()
plt.show()

# =========================================================
# 7️⃣ Correlation Analysis
# =========================================================
corr_cols = ['confirmed', 'deaths', 'recovered', 'active', 'new_cases', 'new_deaths', 'new_recovered']
corr_data = df[[c for c in corr_cols if c in df.columns]]

plt.figure(figsize=(8,6))
sns.heatmap(corr_data.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Between COVID-19 Metrics')
plt.tight_layout()
plt.show()

# =========================================================
# 8️⃣ WHO Region Analysis
# =========================================================
if 'who_region' in df.columns:
    region_summary = df.groupby('who_region')[['confirmed', 'deaths', 'recovered']].sum().reset_index()
    plt.figure(figsize=(10,6))
    sns.barplot(x='who_region', y='confirmed', data=region_summary, palette='cool')
    plt.title('Total Confirmed Cases by WHO Region')
    plt.xlabel('WHO Region')
    plt.ylabel('Confirmed Cases')
    plt.tight_layout()
    plt.show()

# =========================================================
# 9️⃣ Key Insights
# =========================================================
total_confirmed = df['confirmed'].sum()
total_deaths = df['deaths'].sum()
total_recovered = df['recovered'].sum()

print("\n========= GLOBAL SUMMARY =========")
print(f"🌍 Total Confirmed Cases: {total_confirmed:,}")
print(f"💀 Total Deaths: {total_deaths:,}")
print(f"💚 Total Recovered: {total_recovered:,}")
print(f"⚰️ Global Mortality Rate: {(total_deaths/total_confirmed)*100:.2f}%")
print("===================================")

print("\n✅ COVID-19 Data Analysis Completed Successfully!")
