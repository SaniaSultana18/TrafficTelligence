import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------- Setup --------------------
# Create plots folder if it doesn't exist
plots_folder = "plots"
os.makedirs(plots_folder, exist_ok=True)

# -------------------- Load Cleaned Dataset --------------------
data = pd.read_csv("cleaned_traffic_data.csv")

# -------------------- Basic Info --------------------
print("First 5 rows:")
print(data.head())

print("\nDataset Info:")
print(data.info())

print("\nMissing Values:")
print(data.isnull().sum())

# -------------------- Visualizations --------------------
# Function to save plots
def save_plot(fig, filename):
    path = os.path.join(plots_folder, filename)
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)

# 1️⃣ Traffic Volume Over Time
fig = plt.figure(figsize=(12,6))
sns.lineplot(x='date_time', y='traffic_volume', data=data)
plt.title('Traffic Volume Over Time')
plt.xlabel('Date & Time')
plt.ylabel('Traffic Volume')
save_plot(fig, "traffic_over_time.png")

# 2️⃣ Hourly Traffic Patterns
fig = plt.figure(figsize=(10,5))
sns.boxplot(x='hour', y='traffic_volume', data=data)
plt.title('Traffic Volume by Hour of Day')
plt.xlabel('Hour')
plt.ylabel('Traffic Volume')
save_plot(fig, "traffic_by_hour.png")

# 3️⃣ Weekday Traffic Patterns
fig = plt.figure(figsize=(10,5))
sns.boxplot(x='weekday', y='traffic_volume', data=data)
plt.title('Traffic Volume by Weekday')
plt.xlabel('Weekday (0=Mon)')
plt.ylabel('Traffic Volume')
save_plot(fig, "traffic_by_weekday.png")

# 4️⃣ Monthly Traffic Patterns
fig = plt.figure(figsize=(10,5))
sns.boxplot(x='month', y='traffic_volume', data=data)
plt.title('Traffic Volume by Month')
plt.xlabel('Month')
plt.ylabel('Traffic Volume')
save_plot(fig, "traffic_by_month.png")

# 5️⃣ Traffic vs Weather
fig = plt.figure(figsize=(12,5))
sns.boxplot(x='weather_main', y='traffic_volume', data=data)
plt.title('Traffic Volume by Weather')
plt.xlabel('Weather')
plt.ylabel('Traffic Volume')
save_plot(fig, "traffic_by_weather.png")

# 6️⃣ Correlation Heatmap
numeric_cols = ['temp_celsius','rain_1h','snow_1h','clouds_all','traffic_volume']
fig = plt.figure(figsize=(8,6))
sns.heatmap(data[numeric_cols].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
save_plot(fig, "correlation_heatmap.png")

print("✅ All plots saved in the 'plots' folder!")


