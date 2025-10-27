# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# # 1️⃣ Load dataset
# data = pd.read_csv('data/archive/Metro_Interstate_Traffic_Volume.csv')

# # 2️⃣ Initial exploration
# print("🔹 First 5 rows of dataset:")
# print(data.head())

# print("\n🔹 Dataset Info:")
# print(data.info())

# print("\n🔹 Missing Values:")
# print(data.isnull().sum())

# print("\n🔹 Statistical Summary:")
# print(data.describe())

# # 3️⃣ Data Cleaning & Feature Engineering
# # Fill missing holiday values
# data['holiday'] = data['holiday'].fillna('None')

# # Convert date_time to datetime
# data['date_time'] = pd.to_datetime(data['date_time'])

# # Extract time features
# data['hour'] = data['date_time'].dt.hour
# data['day'] = data['date_time'].dt.day
# data['month'] = data['date_time'].dt.month
# data['year'] = data['date_time'].dt.year
# data['weekday'] = data['date_time'].dt.weekday  # 0=Monday

# # Convert temperature to Celsius
# data['temp_celsius'] = data['temp'] - 273.15

# # Remove duplicates
# data = data.drop_duplicates()

# # Preview cleaned dataset
# print("\n🔹 Cleaned Data Preview:")
# print(data.head())



# import matplotlib.pyplot as plt
# import seaborn as sns

# # --- Step 1: Traffic Volume Over Time ---
# plt.figure(figsize=(12,6))
# sns.lineplot(x='date_time', y='traffic_volume', data=data)
# plt.title('Traffic Volume Over Time')
# plt.xlabel('Date & Time')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # --- Step 2: Hourly Traffic Patterns ---
# plt.figure(figsize=(10,5))
# sns.boxplot(x='hour', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Hour of Day')
# plt.xlabel('Hour')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # --- Step 3: Weekday Traffic Patterns ---
# plt.figure(figsize=(10,5))
# sns.boxplot(x='weekday', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weekday')
# plt.xlabel('Weekday (0=Monday)')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # --- Step 4: Monthly Traffic Patterns ---
# plt.figure(figsize=(10,5))
# sns.boxplot(x='month', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Month')
# plt.xlabel('Month')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # --- Step 5: Traffic vs Weather ---
# plt.figure(figsize=(12,5))
# sns.boxplot(x='weather_main', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weather')
# plt.xlabel('Weather')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # --- Step 6: Correlation Heatmap ---
# plt.figure(figsize=(8,6))
# numeric_cols = ['temp_celsius','rain_1h','snow_1h','clouds_all','traffic_volume']
# sns.heatmap(data[numeric_cols].corr(), annot=True, cmap='coolwarm')
# plt.title('Correlation Heatmap')
# plt.show()
# plt.close()




# # 4️⃣ Exploration after cleaning
# print("\n🔹 Column Names:")
# print(data.columns)

# print("\n🔹 Duplicate rows count:", data.duplicated().sum())

# print("\n🔹 Unique value samples:")
# for col in data.columns:
#     print(f"{col}: {data[col].unique()[:5]}")  # first 5 unique values per column

# # 5️⃣ Visualization
# plt.figure(figsize=(10,5))
# sns.lineplot(x='date_time', y='traffic_volume', data=data)
# plt.title('Traffic Volume Over Time')
# plt.xlabel('Date & Time')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# # --- Visualizations for Traffic Patterns ---

# import matplotlib.pyplot as plt
# import seaborn as sns

# # 1️⃣ Traffic Volume by Hour of Day
# plt.figure(figsize=(10,5))
# sns.boxplot(x='hour', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Hour of Day')
# plt.xlabel('Hour of Day')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# # 2️⃣ Traffic Volume by Weekday
# plt.figure(figsize=(10,5))
# sns.boxplot(x='weekday', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weekday (0=Mon, 6=Sun)')
# plt.xlabel('Weekday')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # 3️⃣ Traffic Volume by Month
# plt.figure(figsize=(12,5))
# sns.boxplot(x='month', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Month')
# plt.xlabel('Month')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # 4️⃣ Traffic Volume by Weather Main Category
# plt.figure(figsize=(12,5))
# sns.boxplot(x='weather_main', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weather')
# plt.xlabel('Weather')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()

# # 5️⃣ Traffic Volume over Time (already done previously)
# plt.figure(figsize=(15,5))
# sns.lineplot(x='date_time', y='traffic_volume', data=data)
# plt.title('Traffic Volume Over Time')
# plt.xlabel('Date & Time')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# import matplotlib.pyplot as plt
# import seaborn as sns

# # 1. Traffic by Hour
# plt.figure(figsize=(10,5))
# sns.boxplot(x='hour', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Hour')
# plt.show()
# plt.close()

# # 2. Traffic by Weekday
# plt.figure(figsize=(10,5))
# sns.boxplot(x='weekday', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weekday')
# plt.show()
# plt.close()

# # 3. Traffic by Month
# plt.figure(figsize=(12,5))
# sns.boxplot(x='month', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Month')
# plt.show()
# plt.close()

# # 4. Traffic by Weather
# plt.figure(figsize=(12,5))
# sns.boxplot(x='weather_main', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weather')
# plt.show()
# plt.close()


# plt.figure(figsize=(12,5))
# sns.lineplot(x='date_time', y='traffic_volume', data=data)
# plt.title('Traffic Volume Over Time')
# plt.xlabel('Date & Time')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# plt.figure(figsize=(10,5))
# sns.boxplot(x='hour', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Hour')
# plt.show()
# plt.close()


# plt.figure(figsize=(10,5))
# sns.boxplot(x='weekday', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weekday')
# plt.show()
# plt.close()


# plt.figure(figsize=(10,5))
# sns.scatterplot(x='temp_celsius', y='traffic_volume', data=data)
# plt.title('Traffic Volume vs Temperature')
# plt.show()
# plt.close()


# plt.figure(figsize=(12,6))
# sns.boxplot(x='weather_main', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weather')
# plt.show()
# plt.close()




# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# # ---------- 1. Correlation Analysis ----------
# # Compute correlation matrix for numeric columns
# corr = data[['temp_celsius', 'rain_1h', 'snow_1h', 'clouds_all', 'traffic_volume']].corr()

# plt.figure(figsize=(8,6))
# sns.heatmap(corr, annot=True, cmap='coolwarm')
# plt.title('Correlation Matrix')
# plt.show()
# plt.close()


# # ---------- 2. Traffic Volume vs Hour ----------
# plt.figure(figsize=(10,5))
# sns.boxplot(x='hour', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Hour of Day')
# plt.xlabel('Hour')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# # ---------- 3. Traffic Volume vs Day of Week ----------
# plt.figure(figsize=(10,5))
# sns.boxplot(x='weekday', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Day of Week (0=Mon)')
# plt.xlabel('Weekday')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# # ---------- 4. Traffic Volume vs Holiday ----------
# plt.figure(figsize=(12,5))
# sns.boxplot(x='holiday', y='traffic_volume', data=data)
# plt.title('Traffic Volume on Holidays')
# plt.xlabel('Holiday')
# plt.ylabel('Traffic Volume')
# plt.xticks(rotation=45)
# plt.show()
# plt.close()


# # ---------- 5. Traffic Volume vs Weather ----------
# plt.figure(figsize=(12,5))
# sns.boxplot(x='weather_main', y='traffic_volume', data=data)
# plt.title('Traffic Volume by Weather Type')
# plt.xlabel('Weather')
# plt.ylabel('Traffic Volume')
# plt.show()
# plt.close()


# # ---------- 6. Hourly Average Traffic Over Time ----------
# hourly_avg = data.groupby('hour')['traffic_volume'].mean().reset_index()
# plt.figure(figsize=(10,5))
# sns.lineplot(x='hour', y='traffic_volume', data=hourly_avg, marker='o')
# plt.title('Average Traffic Volume by Hour')
# plt.xlabel('Hour')
# plt.ylabel('Average Traffic Volume')
# plt.show()
# plt.close()



# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
# import matplotlib.pyplot as plt
# import seaborn as sns

# # 1️⃣ Optional Feature Engineering
# # Weekend indicator
# data['is_weekend'] = data['weekday'].isin([5,6]).astype(int)

# # Rush hour indicator
# data['is_rush_hour'] = data['hour'].isin([7,8,9,16,17,18]).astype(int)

# # One-hot encoding for categorical variables
# data_model = pd.get_dummies(data, columns=['weather_main','holiday'], drop_first=True)

# # 2️⃣ Split Features & Target
# X = data_model.drop(['traffic_volume','date_time'], axis=1)
# y = data_model['traffic_volume']

# # 3️⃣ Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # Optional: Standard scaling (not necessary for Random Forest, but okay for Linear Regression)
# scaler = StandardScaler()
# X_train_scaled = scaler.fit_transform(X_train)
# X_test_scaled = scaler.transform(X_test)

# # 4️⃣ Train Random Forest Regressor
# rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
# rf.fit(X_train, y_train)  # Using unscaled features

# # 5️⃣ Predictions
# y_pred = rf.predict(X_test)

# # 6️⃣ Evaluate Model
# rmse = mean_squared_error(y_test, y_pred, squared=False)
# mae = mean_absolute_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)

# print(f"✅ Random Forest Regression Results:")
# print(f"RMSE: {rmse:.2f}")
# print(f"MAE: {mae:.2f}")
# print(f"R2 Score: {r2:.2f}")

# # 7️⃣ Feature Importance
# importances = rf.feature_importances_
# feat_importance = pd.Series(importances, index=X.columns).sort_values(ascending=False)

# plt.figure(figsize=(12,6))
# sns.barplot(x=feat_importance[:15], y=feat_importance.index[:15])
# plt.title('Top 15 Feature Importances')
# plt.xlabel('Importance')
# plt.ylabel('Feature')
# plt.show()
# plt.close()



# # --------------------- FEATURE ENGINEERING ---------------------
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import mean_squared_error, r2_score
# import matplotlib.pyplot as plt

# # Assuming 'data' is your cleaned DataFrame

# # 1️⃣ Create extra features
# data['is_weekend'] = data['weekday'].apply(lambda x: 1 if x >= 5 else 0)
# data['is_rush_hour'] = data['hour'].apply(lambda x: 1 if x in [7,8,9,16,17,18] else 0)

# # 2️⃣ One-hot encode categorical features
# data = pd.get_dummies(data, columns=['weather_main','holiday'], drop_first=True)

# # --------------------- PREPARE DATA ---------------------
# X = data.drop(['traffic_volume','date_time'], axis=1)
# y = data['traffic_volume']

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # --------------------- MODEL TRAINING ---------------------
# model = RandomForestRegressor(n_estimators=100, random_state=42)
# model.fit(X_train, y_train)

# y_pred = model.predict(X_test)

# # --------------------- EVALUATION ---------------------
# rmse = mean_squared_error(y_test, y_pred, squared=False)
# r2 = r2_score(y_test, y_pred)

# print(f"RMSE: {rmse}")
# print(f"R² Score: {r2}")

# # --------------------- FEATURE IMPORTANCE ---------------------
# feat_importances = pd.Series(model.feature_importances_, index=X.columns)
# plt.figure(figsize=(10,6))
# feat_importances.nlargest(10).plot(kind='barh')
# plt.title("Top 10 Important Features for Traffic Volume")
# plt.show()
# plt.close()


# # ------------------ Step 0: Imports ------------------
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import OneHotEncoder, StandardScaler
# from sklearn.compose import ColumnTransformer
# from sklearn.pipeline import Pipeline
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import mean_squared_error, r2_score

# # ------------------ Step 1: Load Data ------------------
# data = pd.read_csv('data/archive/Metro_Interstate_Traffic_Volume.csv')

# # Fill missing holiday values
# data['holiday'] = data['holiday'].fillna('None')

# # Convert date_time to datetime
# data['date_time'] = pd.to_datetime(data['date_time'])

# # Feature engineering
# data['hour'] = data['date_time'].dt.hour
# data['day'] = data['date_time'].dt.day
# data['month'] = data['date_time'].dt.month
# data['year'] = data['date_time'].dt.year
# data['weekday'] = data['date_time'].dt.weekday
# data['temp_celsius'] = data['temp'] - 273.15

# # Remove duplicates
# data = data.drop_duplicates()

# # ------------------ Step 2: Features & Target ------------------
# X = data[['temp_celsius', 'rain_1h', 'snow_1h', 'clouds_all', 'hour', 'day', 'month', 'weekday', 'holiday', 'weather_main']]
# y = data['traffic_volume']

# # Train-test split
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # ------------------ Step 3: Preprocessing ------------------
# numeric_features = ['temp_celsius', 'rain_1h', 'snow_1h', 'clouds_all', 'hour', 'day', 'month', 'weekday']
# categorical_features = ['holiday', 'weather_main']

# preprocessor = ColumnTransformer(
#     transformers=[
#         ('num', StandardScaler(), numeric_features),
#         ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
#     ]
# )

# # ------------------ Step 4: Build Model ------------------
# model = Pipeline(steps=[
#     ('preprocessor', preprocessor),
#     ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
# ])

# # Train the model
# model.fit(X_train, y_train)

# # Predict on test set
# y_pred = model.predict(X_test)

# # ------------------ Step 5: Evaluate Model ------------------
# print("✅ Model Evaluation:")
# print("R2 Score:", r2_score(y_test, y_pred))
# print("RMSE:", mean_squared_error(y_test, y_pred, squared=False))


# # ------------------ Traffic Volume Prediction Pipeline ------------------

# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import OneHotEncoder
# from sklearn.compose import ColumnTransformer
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
# import numpy as np

# # 1️⃣ Load dataset
# data = pd.read_csv('data/archive/Metro_Interstate_Traffic_Volume.csv')

# # 2️⃣ Data Cleaning & Feature Engineering
# data['holiday'] = data['holiday'].fillna('None')
# data['date_time'] = pd.to_datetime(data['date_time'])
# data['hour'] = data['date_time'].dt.hour
# data['day'] = data['date_time'].dt.day
# data['month'] = data['date_time'].dt.month
# data['year'] = data['date_time'].dt.year
# data['weekday'] = data['date_time'].dt.weekday
# data['temp_celsius'] = data['temp'] - 273.15
# data = data.drop_duplicates()

# # 3️⃣ Prepare features and target
# features = ['hour', 'day', 'month', 'year', 'weekday', 'temp_celsius',
#             'rain_1h', 'snow_1h', 'clouds_all', 'weather_main', 'holiday']
# X = data[features]
# y = data['traffic_volume']

# # 4️⃣ One-hot encode categorical features
# categorical_features = ['weather_main', 'holiday']
# numeric_features = ['hour', 'day', 'month', 'year', 'weekday',
#                     'temp_celsius', 'rain_1h', 'snow_1h', 'clouds_all']

# preprocessor = ColumnTransformer(
#     transformers=[
#         ('num', 'passthrough', numeric_features),
#         ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
#     ]
# )

# X_encoded = preprocessor.fit_transform(X)

# # 5️⃣ Split data into training and test sets
# X_train, X_test, y_train, y_test = train_test_split(
#     X_encoded, y, test_size=0.2, random_state=42
# )

# # 6️⃣ Train Random Forest Regressor
# rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
# rf_model.fit(X_train, y_train)

# # 7️⃣ Make predictions
# y_pred = rf_model.predict(X_test)

# # 8️⃣ Evaluate model
# mae = mean_absolute_error(y_test, y_pred)
# rmse = mean_squared_error(y_test, y_pred, squared=False)
# r2 = r2_score(y_test, y_pred)

# print(f"MAE: {mae:.2f}")
# print(f"RMSE: {rmse:.2f}")
# print(f"R² Score: {r2:.2f}")

# # 9️⃣ Feature Importance
# encoded_feature_names = numeric_features + list(
#     preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_features)
# )
# importances = rf_model.feature_importances_
# sorted_idx = np.argsort(importances)[::-1]

# print("\nTop 10 Important Features:")
# for i in sorted_idx[:10]:
#     print(f"{encoded_feature_names[i]}: {importances[i]:.4f}")


# # ✅ Final EDA Check — Missing Values & Dataset Info
# print("\n--- Checking for Missing Values ---")
# print(data.isnull().sum())

# print("\n--- Dataset Info ---")
# print(data.info())


# # ------------------ Save cleaned dataset ------------------
# data.to_csv("cleaned_traffic_data.csv", index=False)
# print("✅ Cleaned dataset saved as 'cleaned_traffic_data.csv'")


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
