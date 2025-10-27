# predict_traffic.py
import joblib
import pandas as pd

# Load pipeline
model = joblib.load("traffic_volume_model.pkl")
print("✅ Model loaded successfully!")

def predict_traffic(input_data):
    df = pd.DataFrame([input_data])
    predicted_volume = model.predict(df)
    return predicted_volume[0]

# Example input
sample_input = {
    'temp_celsius': 20,
    'rain_1h': 0.0,
    'snow_1h': 0.0,
    'clouds_all': 40,
    'hour': 9,
    'day': 2,
    'month': 10,
    'weekday': 1,
    'weather_main': 'Clouds'
}

predicted_volume = predict_traffic(sample_input)
print(f"Predicted Traffic Volume: {predicted_volume:.0f}")
