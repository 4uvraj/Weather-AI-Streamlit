import streamlit as st
import time
from app.weather_api import get_weather
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Weather AI", page_icon="🌦", layout="centered")

st.title("🌦 Weather AI Chat Advisor")

# ---------- WEATHER ICON MAPPER ----------
def weather_icon(code):
    if code == 0:
        return "☀️ Clear Sky"
    elif code <= 3:
        return "🌤 Partly Cloudy"
    elif code <= 48:
        return "☁️ Cloudy"
    elif code <= 67:
        return "🌧 Rain"
    elif code <= 77:
        return "❄️ Snow"
    else:
        return "🌩 Storm"

# ---------- CHAT HISTORY ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- CHAT UI ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- INPUT ----------
city = st.chat_input("Ask weather for city...")

if city:

    st.session_state.messages.append({"role": "user", "content": city})

    with st.chat_message("user"):
        st.write(city)

    # ---------- PROGRESS BAR ----------
    progress = st.progress(0)

    for i in range(30):
        time.sleep(0.01)
        progress.progress(i + 1)

    weather = get_weather(city)

    if weather is None:
        with st.chat_message("assistant"):
            st.error("City not found")

    else:

        icon = weather_icon(weather["weathercode"])

        # ---------- WEATHER CARD ----------
        with st.chat_message("assistant"):
            st.markdown(f"""
            ### 📊 Weather Report
            {icon}

            🌡 Temperature: **{weather['temperature']} °C**  
            💨 Wind Speed: **{weather['windspeed']} km/h**
            """)

        progress.progress(60)

        # ---------- PROMPT ----------
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a smart weather advisor."),
            ("human", """
Temperature: {temperature}
Wind Speed: {windspeed}
Weather Code: {weathercode}

Give friendly human advice.
""")
        ])

        llm = HuggingFaceEndpoint(
            repo_id="HuggingFaceH4/zephyr-7b-beta",
            task="text-generation"
        )

        model = ChatHuggingFace(llm=llm)

        final_prompt = prompt.invoke(weather)
        response = model.invoke(final_prompt)

        progress.progress(100)
        progress.empty()

        with st.chat_message("assistant"):
            st.markdown(response.content)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response.content
        })
