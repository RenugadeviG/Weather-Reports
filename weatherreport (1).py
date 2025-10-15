# 🌈 Ultra-Colorful Real-Time Weather and Air Quality Dashboard

import streamlit as st
import requests
import pandas as pd
import datetime
import plotly.express as px   # 🧁 For colorful interactive charts

# ---------------------------
# 🔑 API Configuration
# ---------------------------
API_KEY = "ec8986600c83bb7bc2b7824360beca4d"
WEATHER_URL = "http://api.openweathermap.org/data/2.5/weather"
AIR_URL = "http://api.openweathermap.org/data/2.5/air_pollution"

# ---------------------------
# 🌍 Streamlit Setup
# ---------------------------
st.set_page_config(page_title="🌈 Weather Report", layout="wide")

# ---------------------------
# 🎨 Custom CSS (Vibrant & Animated)
# ---------------------------
st.markdown("""
    <style>
        @keyframes gradientAnimation {
            0% {background-position: 0% 50%;}
            50% {background-position: 100% 50%;}
            100% {background-position: 0% 50%;}
        }
        body {
            background: linear-gradient(-45deg, #ff9a9e, #fad0c4, #a1c4fd, #c2e9fb);
            background-size: 400% 400%;
            animation: gradientAnimation 12s ease infinite;
            font-family: 'Poppins', sans-serif;
            color: #333;
        }
        .title {
            text-align: center;
            font-size: 35px;
            font-weight: bold;
            color: white;
            background: linear-gradient(90deg, #00c6ff, #0072ff);
            border-radius: 15px;
            padding: 15px;
            margin-bottom: 25px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        }
        .metric-card {
            border-radius: 15px;
            padding: 20px;
            text-align: center;
            color: white;
            font-size: 20px;
            font-weight: 600;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
            transition: transform 0.2s ease;
        }
        .metric-card:hover {
            transform: scale(1.05);
        }
        .aqi-card {
            font-weight: bold;
            text-align: center;
            border-radius: 12px;
            color: white;
            padding: 12px;
            margin-top: 10px;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>🌍 Weather Dashboard</div>", unsafe_allow_html=True)

# ---------------------------
# 🏙️ City Input
# ---------------------------
city = st.text_input("🏙️ Enter City Name", "Paris")

# ---------------------------
# 📦 Helper Functions
# ---------------------------
def get_weather(city):
    url = f"{WEATHER_URL}?q={city}&appid={API_KEY}&units=metric"
    try:
        return requests.get(url).json()
    except Exception as e:
        st.error(f"Error fetching weather data: {e}")
        return {}

def get_air_quality(lat, lon):
    url = f"{AIR_URL}?lat={lat}&lon={lon}&appid={API_KEY}"
    try:
        return requests.get(url).json()
    except Exception as e:
        st.error(f"Error fetching air quality data: {e}")
        return {}

# ---------------------------
# 📊 Display Dashboard
# ---------------------------
if city:
    data = get_weather(city)
    if data.get("main"):
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        visibility = data.get("visibility", 0) / 1000
        wind = data["wind"]["speed"]
        condition = data["weather"][0]["description"].capitalize()
        icon = data["weather"][0]["icon"]
        lat, lon = data["coord"]["lat"], data["coord"]["lon"]

        # 🌤 Weather Overview
        st.markdown(f"### 📍 Weather Overview — *{city.title()}*")
        col1, col2, col3 = st.columns(3)
        col1.markdown(f"<div class='metric-card' style='background:linear-gradient(135deg,#f093fb,#f5576c);'>🌡️<br>{temp}°C<br><small>Temperature</small></div>", unsafe_allow_html=True)
        col2.markdown(f"<div class='metric-card' style='background:linear-gradient(135deg,#fad0c4,#ffd1ff);'>💧<br>{humidity}%<br><small>Humidity</small></div>", unsafe_allow_html=True)
        col3.markdown(f"<div class='metric-card' style='background:linear-gradient(135deg,#a18cd1,#fbc2eb);'>🌬️<br>{wind} m/s<br><small>Wind Speed</small></div>", unsafe_allow_html=True)

        col4, col5, col6 = st.columns(3)
        col4.markdown(f"<div class='metric-card' style='background:linear-gradient(135deg,#fddb92,#d1fdff);'>📈<br>{pressure} hPa<br><small>Pressure</small></div>", unsafe_allow_html=True)
        col5.markdown(f"<div class='metric-card' style='background:linear-gradient(135deg,#f6d365,#fda085);'>👁️<br>{visibility:.1f} km<br><small>Visibility</small></div>", unsafe_allow_html=True)
        col6.image(f"http://openweathermap.org/img/wn/{icon}@2x.png", width=90)
        col6.markdown(f"<h4 style='text-align:center;'>{condition}</h4>", unsafe_allow_html=True)

        # 🗺️ Map Section
        st.markdown("### 🗺️ City Location Map")
        st.map(pd.DataFrame([[lat, lon]], columns=["lat", "lon"]))

        # 🌫️ Air Quality Section
        st.markdown("### 🌫️ Air Quality Index (AQI)")
        air_data = get_air_quality(lat, lon)
        if "list" in air_data:
            aqi = air_data["list"][0]["main"]["aqi"]
            components = air_data["list"][0]["components"]

            aqi_colors = {
                1: ("Good 😊", "#4CAF50"),
                2: ("Fair 🙂", "#8BC34A"),
                3: ("Moderate 😐", "#FFC107"),
                4: ("Poor 😷", "#FF5722"),
                5: ("Very Poor 🤢", "#9C27B0")
            }
            meaning, color = aqi_colors.get(aqi, ("Unknown", "#607D8B"))
            st.markdown(f"<div class='aqi-card' style='background-color:{color};'>Air Quality: {aqi} — {meaning}</div>", unsafe_allow_html=True)

            # 🎨 Air Quality Pie Chart (Visual Composition)
            st.markdown("### 🌀 Pollutant Composition (Pie Chart)")
            df_pollutants = pd.DataFrame({
                "Pollutant": components.keys(),
                "Concentration (μg/m³)": components.values()
            })

            fig = px.pie(
                df_pollutants,
                names="Pollutant",
                values="Concentration (μg/m³)",
                color_discrete_sequence=px.colors.qualitative.Set3,
                title="Air Quality Composition"
            )
            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("Air Quality data unavailable.")

        # 🌡️ Temperature Comparison Chart (Bar Chart)
        st.markdown("### 📊 Temperature Variation (Last 7 Days – Simulated)")

        days = [datetime.date.today() - datetime.timedelta(days=i) for i in range(6, -1, -1)]
        temps = [temp - i * 0.4 for i in range(7)]

        df_chart = pd.DataFrame({
            "Date": [d.strftime("%b %d") for d in days],
            "Temperature (°C)": temps
        })

        fig_temp = px.bar(
            df_chart,
            x="Date",
            y="Temperature (°C)",
            color="Temperature (°C)",
            color_continuous_scale="turbo",
            title="Daily Temperature Changes (Simulated)",
        )
        st.plotly_chart(fig_temp, use_container_width=True)

        st.markdown("""
        <p style='text-align:center; color:#444; font-size:16px;'>
        📅 The above charts visualize temperature variation and pollutant composition for the selected city.
        </p>
        """, unsafe_allow_html=True)

    else:
        st.error("❌ City not found or API error.")
