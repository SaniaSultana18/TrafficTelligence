# import streamlit as st
# import joblib
# import pandas as pd

# # Load model
# model = joblib.load("traffic_volume_model.pkl")

# # Set page config
# st.set_page_config(page_title="TrafficTelligence", layout="wide")

# # Banner
# st.markdown(
#     """
#     <div style="background: linear-gradient(90deg, #4CAF50, #00BCD4);
#                 padding: 20px; border-radius: 10px; text-align: center;">
#         <h1 style="color: white;">🚦 TrafficTelligence</h1>
#         <p style="color: white; font-size:18px;">Predict Traffic Volume Instantly</p>
#     </div>
#     """, unsafe_allow_html=True
# )

# st.write("\n")

# # Input Section
# with st.expander("🛠️ Enter Traffic Details", expanded=True):
#     col1, col2 = st.columns(2)

#     with col1:
#         temp_celsius = st.number_input("🌡️ Temperature (°C)", -10.0, 50.0, 20.0)
#         rain_1h = st.number_input("🌧️ Rainfall (mm/h)", 0.0, 50.0, 0.0)
#         snow_1h = st.number_input("❄️ Snowfall (mm/h)", 0.0, 50.0, 0.0)
#         clouds_all = st.slider("☁️ Cloudiness (%)", 0, 100, 40)
#         hour = st.slider("⏰ Hour of Day", 0, 23, 9)
    
#     with col2:
#         weather_main = st.selectbox("🌤️ Weather Condition", ["Clear", "Clouds", "Rain", "Mist", "Snow", "Drizzle", "Fog"])
#         weather_description = st.selectbox(
#             "📝 Weather Description",
#             ["clear sky", "few clouds", "scattered clouds", "broken clouds",
#              "shower rain", "rain", "thunderstorm", "snow", "mist"]
#         )
#         holiday = st.selectbox(
#             "🎉 Holiday",
#             ["None", "Labor Day", "Thanksgiving", "Christmas", "New Year’s Day", "Independence Day"]
#         )
#         day = st.slider("📅 Day of Month", 1, 31, 2)
#         month = st.slider("🗓️ Month", 1, 12, 10)
#         year = st.selectbox("📆 Year", [2012, 2013, 2014, 2015, 2016, 2017, 2018])
#         weekday = st.selectbox("🗓️ Day of Week (0=Mon, 6=Sun)", [0, 1, 2, 3, 4, 5, 6])

# st.write("\n")

# # Predict Button
# if st.button("🚗 Predict Traffic Volume"):
#     input_data = pd.DataFrame([{
#         "holiday": holiday,
#         "temp_celsius": temp_celsius,
#         "rain_1h": rain_1h,
#         "snow_1h": snow_1h,
#         "clouds_all": clouds_all,
#         "weather_main": weather_main,
#         "weather_description": weather_description,
#         "hour": hour,
#         "day": day,
#         "month": month,
#         "year": year,
#         "weekday": weekday
#     }])
    
#     try:
#         predicted_volume = model.predict(input_data)[0]
#         # Display prediction in a big card
#         st.markdown(
#             f"""
#             <div style="background-color: #FFEB3B; padding: 30px; border-radius: 15px; text-align:center;">
#                 <h2 style="font-size:36px; color:#333;">🚦 Estimated Traffic Volume</h2>
#                 <p style="font-size:28px; font-weight:bold;">{int(predicted_volume)} vehicles/hour</p>
#             </div>
#             """, unsafe_allow_html=True
#         )
#     except Exception as e:
#         st.error(f"⚠️ Error during prediction: {e}")


import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("traffic_volume_model.pkl")

# Page config
st.set_page_config(page_title="TrafficTelligence", layout="wide")

# Page background gradient
st.markdown(
    """
    <style>
    body {
        background: linear-gradient(to right, #e0f7fa, #ffffff);
    }
    </style>
    """, unsafe_allow_html=True
)

# Banner
st.markdown(
    """
    <div style="background: linear-gradient(90deg, #4CAF50, #00BCD4);
                padding: 25px; border-radius: 15px; text-align: center;">
        <h1 style="color: white;">🚦 TrafficTelligence</h1>
        <p style="color: white; font-size:18px;">Predict Traffic Volume Instantly</p>
    </div>
    """, unsafe_allow_html=True
)

st.write("\n")

# Input Section in card
st.markdown(
    "<div style='background-color: #f1f8e9; padding: 20px; border-radius: 15px;'>", unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    temp_celsius = st.number_input("🌡️ Temperature (°C)", -10.0, 50.0, 20.0)
    rain_1h = st.number_input("🌧️ Rainfall (mm/h)", 0.0, 50.0, 0.0)
    snow_1h = st.number_input("❄️ Snowfall (mm/h)", 0.0, 50.0, 0.0)
    clouds_all = st.slider("☁️ Cloudiness (%)", 0, 100, 40)
    hour = st.slider("⏰ Hour of Day", 0, 23, 9)

with col2:
    weather_main = st.selectbox("🌤️ Weather Condition", ["Clear", "Clouds", "Rain", "Mist", "Snow", "Drizzle", "Fog"])
    weather_description = st.selectbox(
        "📝 Weather Description",
        ["clear sky", "few clouds", "scattered clouds", "broken clouds",
         "shower rain", "rain", "thunderstorm", "snow", "mist"]
    )
    holiday = st.selectbox(
        "🎉 Holiday",
        ["None", "Labor Day", "Thanksgiving", "Christmas", "New Year’s Day", "Independence Day"]
    )
    day = st.slider("📅 Day of Month", 1, 31, 2)
    month = st.slider("🗓️ Month", 1, 12, 10)
    year = st.selectbox("📆 Year", [2012, 2013, 2014, 2015, 2016, 2017, 2018])
    weekday = st.selectbox("🗓️ Day of Week (0=Mon, 6=Sun)", [0, 1, 2, 3, 4, 5, 6])

st.markdown("</div>", unsafe_allow_html=True)  # Close input card

st.write("\n")

# Predict Button
if st.button("🚗 Predict Traffic Volume"):
    input_data = pd.DataFrame([{
        "holiday": holiday,
        "temp_celsius": temp_celsius,
        "rain_1h": rain_1h,
        "snow_1h": snow_1h,
        "clouds_all": clouds_all,
        "weather_main": weather_main,
        "weather_description": weather_description,
        "hour": hour,
        "day": day,
        "month": month,
        "year": year,
        "weekday": weekday
    }])
    
    try:
        predicted_volume = model.predict(input_data)[0]
        
        # Dynamic color based on traffic volume
        if predicted_volume < 2000:
            color = "#8BC34A"  # green
        elif predicted_volume < 4000:
            color = "#FFC107"  # orange
        else:
            color = "#F44336"  # red
        
        # Prediction card
        st.markdown(
            f"""
            <div style="background-color: {color}; padding: 30px; border-radius: 15px; text-align:center;">
                <h2 style="font-size:36px; color:#333;">🚦 Estimated Traffic Volume</h2>
                <p style="font-size:28px; font-weight:bold;">{int(predicted_volume)} vehicles/hour</p>
            </div>
            """, unsafe_allow_html=True
        )
        
        # Mini metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("⏰ Hour", hour)
        col2.metric("📅 Day", day)
        col3.metric("🗓️ Month", month)
        
    except Exception as e:
        st.error(f"⚠️ Error during prediction: {e}")

# Footer
st.markdown(
    "<p style='text-align:center; color: gray;'>© 2025 TrafficTelligence | Developed by Sania Court</p>",
    unsafe_allow_html=True
)
