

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
