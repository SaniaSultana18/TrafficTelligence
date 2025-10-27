
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import OneHotEncoder
# from sklearn.compose import ColumnTransformer
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
# import joblib
# import numpy as np

# # 1️⃣ Load dataset
# data = pd.read_csv('data/archive/Metro_Interstate_Traffic_Volume.csv')
# print("✅ Data Loaded Successfully")
# print(data.head())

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
# print("✅ Model Trained Successfully")

# # Evaluate model
# y_pred = rf_model.predict(X_test)
# mae = mean_absolute_error(y_test, y_pred)
# rmse = mean_squared_error(y_test, y_pred) ** 0.5  # fixed
# r2 = r2_score(y_test, y_pred)

# print("\n--- Model Evaluation ---")
# print(f"MAE: {mae:.2f}")
# print(f"RMSE: {rmse:.2f}")
# print(f"R² Score: {r2:.2f}")


# # 8️⃣ Save the trained model
# joblib.dump(rf_model, 'traffic_volume_model.pkl')
# print("✅ Model saved as 'traffic_volume_model.pkl'")


# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import numpy as np


# Load cleaned dataset
df = pd.read_csv("cleaned_traffic_data.csv")
print("✅ Data Loaded Successfully")

# Features and target
X = df[['temp_celsius', 'rain_1h', 'snow_1h', 'clouds_all', 'hour', 'day', 'month', 'weekday', 'weather_main']]
y = df['traffic_volume']

# Identify categorical and numerical columns
categorical_features = ['weather_main']
numerical_features = ['temp_celsius', 'rain_1h', 'snow_1h', 'clouds_all', 'hour', 'day', 'month', 'weekday']

# Preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ]
)

# Full pipeline: preprocessing + model
pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
pipeline.fit(X_train, y_train)
print("✅ Model Trained Successfully")

# Evaluate
y_pred = pipeline.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))  
r2 = r2_score(y_test, y_pred)

print("\n--- Model Evaluation ---")
print(f"MAE: {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R² Score: {r2:.2f}")

# Save pipeline
joblib.dump(pipeline, "traffic_volume_model.pkl")
print("✅ Pipeline model saved as traffic_volume_model.pkl")
