# 🚦 TrafficTelligence: Traffic Volume Predictor

Predict traffic volume (vehicles/hour) using weather, time, and date data with a trained ML model.

## Features
- Input: Temperature, Rain, Snow, Cloudiness, Weather, Hour, Day, Month, Year, Weekday
- Output: Predicted traffic volume
- Interactive app using **Streamlit**

## Installation
git clone <your-repo-link>
cd TrafficTelligence
pip install -r requirements.txt

Usage
streamlit run app.py

Files

app.py → Streamlit app
train_model.py → Model training
predict_traffic.py → Predict traffic
traffic_volume_model.pkl → Saved ML model
plots/ → Visualization plots
cleaned_traffic_data.csv → Dataset

> **Note:** The app predicts traffic volume based on weather and date/time inputs. Make sure to enter realistic values for accurate results.
