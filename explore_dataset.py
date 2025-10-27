

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------ 1️⃣ Load dataset ------------------
data = pd.read_csv('data/archive/Metro_Interstate_Traffic_Volume.csv')

# ------------------ 2️⃣ Initial Exploration ------------------
print("🔹 First 5 rows of dataset:")
print(data.head())

print("\n🔹 Dataset Info:")
print(data.info())

print("\n🔹 Missing Values:")
print(data.isnull().sum())

print("\n🔹 Statistical Summary:")
print(data.describe())

# ------------------ 3️⃣ Data Cleaning & Feature Engineering ------------------
data['holiday'] = data['holiday'].fillna('None')
data['date_time'] = pd.to_datetime(data['date_time'])
data['hour'] = data['date_time'].dt.hour
data['day'] = data['date_time'].dt.day
data['month'] = data['date_time'].dt.month
data['year'] = data['date_time'].dt.year
data['weekday'] = data['date_time'].dt.weekday
data['temp_celsius'] = data['temp'] - 273.15

# Remove duplicates
data = data.drop_duplicates()

# ------------------ 4️⃣ Save cleaned dataset ------------------
data.to_csv("cleaned_traffic_data.csv", index=False)
print("✅ Cleaned dataset saved as 'cleaned_traffic_data.csv' in current folder")

# ------------------ 5️⃣ Optional: Quick Plots ------------------
plt.figure(figsize=(10,5))
sns.boxplot(x='hour', y='traffic_volume', data=data)
plt.title('Traffic Volume by Hour')
plt.show()
plt.close()

plt.figure(figsize=(10,5))
sns.boxplot(x='weekday', y='traffic_volume', data=data)
plt.title('Traffic Volume by Weekday')
plt.show()
plt.close()

plt.figure(figsize=(12,5))
sns.boxplot(x='weather_main', y='traffic_volume', data=data)
plt.title('Traffic Volume by Weather')
plt.show()
plt.close()
