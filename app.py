"""Smart Farming Assistant - FA2 (Generative AI)
Streamlit web app that asks Gemini for region-specific farming advice and
shows it as a clean list with a short "why" for every suggestion.
"""
import json
import os
import datetime

import pandas as pd
import streamlit as st
import google.generativeai as genai

MODEL_NAME = "gemini-3.5-flash"

st.set_page_config(page_title="Smart Farming Assistant", page_icon="🌾", layout="centered")


def get_api_key():
    try:
        if "GEMINI_API_KEY" in st.secrets:
            return st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass
    return os.environ.get("GEMINI_API_KEY", "")


# ---------- Prompt (optimised version, see README for the history) ----------
def build_prompt(country, region, crop, stage, month, topic, prefs, language):
    return f"""You are an agricultural advisor helping a small farmer.
Farmer details:
- Country: {country}
- Region / state: {region}
- Crop (or 'not decided'): {crop}
- Crop stage: {stage}
- Month: {month}
- Topic: {topic}
- Preferences: {', '.join(prefs) if prefs else 'none'}

Give advice that is specific to this region and month. Use simple words a
farmer with no technical background can understand. Do not invent product
names or exact prices. If you are not sure, say so in the caution field.
Write all text in {language}.

Reply ONLY with JSON in this shape:
{{
 "summary": "one or two short sentences",
 "suggestions": [
   {{"title": "short action or crop name", "detail": "one short sentence on what to do", "why": "one short sentence explaining why this works here"}}
 ],
 "caution": "one short warning or tip to check with the local agriculture office"
}}
Give exactly 4 to 5 suggestions."""


def ask_gemini(prompt, temperature, max_tokens, api_key):
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)
    resp = model.generate_content(
        prompt,
        generation_config={
            "temperature": temperature,
            "max_output_tokens": max_tokens,
            "response_mime_type": "application/json",
        },
    )
    return json.loads(resp.text)


def log_use(entry):
    """Simple usage monitoring kept in the session (and shown in the sidebar)."""
    st.session_state.setdefault("log", []).append(entry)


# ---------- UI ----------
st.title("🌾 Smart Farming Assistant")
st.caption("AI advice for farmers in India, Ghana, Canada and beyond. Built with Gemini + Streamlit.")

with st.sidebar:
    st.header("Settings")
    temperature = st.slider("Creativity (temperature)", 0.0, 1.0, 0.3, 0.1,
                            help="Low = steady, factual. High = more varied.")
    max_tokens = st.select_slider("Answer length", options=[3000, 5000, 8000], value=5000,
                                  format_func=lambda x: {3000: "Short", 5000: "Medium", 8000: "Long"}[x])
    language = st.selectbox("Answer language", ["English", "Hindi", "Gujarati", "French", "Twi (Ghana)"])
    st.divider()
    st.subheader("Usage monitor")
    logs = st.session_state.get("log", [])
    st.metric("Questions asked this session", len(logs))
    if logs:
        st.dataframe(pd.DataFrame(logs)[["time", "country", "topic", "seconds"]], hide_index=True)

col1, col2 = st.columns(2)
with col1:
    country = st.selectbox("Country", ["India", "Ghana", "Canada", "Other"])
    region = st.text_input("Region / state", "Gujarat")
    crop = st.text_input("Crop (optional)", "Wheat")
with col2:
    stage = st.selectbox("Crop stage", ["Planning", "Sowing", "Growing", "Flowering", "Harvest"])
    month = st.selectbox("Month", ["January", "February", "March", "April", "May", "June", "July",
                                   "August", "September", "October", "November", "December"],
                         index=datetime.date.today().month - 1)
    topic = st.selectbox("What do you need help with?",
                         ["What to grow", "Irrigation / water", "Pest and disease control",
                          "Soil and fertiliser", "Harvest and storage"])
prefs = st.multiselect("Farming preferences", ["Organic", "Low water use", "Low cost", "Small land (under 2 acres)"])

if st.button("Get advice", type="primary"):
    key = get_api_key()
    if not key:
        st.error("No Gemini API key is set. Add GEMINI_API_KEY in the app secrets.")
    else:
        prompt = build_prompt(country, region, crop or "not decided", stage, month, topic, prefs, language)
        t0 = datetime.datetime.now()
        try:
            with st.spinner("Asking Gemini..."):
                try:
                    data = ask_gemini(prompt, temperature, max_tokens, key)
                except json.JSONDecodeError:
                    # split-and-retry: ask again with a higher limit if the JSON was cut off
                    data = ask_gemini(prompt, temperature, 8000, key)
            st.session_state["last"] = data
            st.session_state["last_meta"] = f"{topic} - {region}, {country}"
            log_use({"time": t0.strftime("%H:%M:%S"), "country": country, "topic": topic,
                     "seconds": round((datetime.datetime.now() - t0).total_seconds(), 1)})
            st.session_state["_rerun"] = True
        except Exception as e:
            st.error("Sorry, the AI could not answer right now. Please try again in a minute.")
            st.caption(f"Technical detail: {type(e).__name__}")

if st.session_state.pop("_rerun", False):
    st.rerun()  # refresh the usage monitor in the sidebar

data = st.session_state.get("last")
if data:
    st.subheader("Advice for " + st.session_state.get("last_meta", ""))
    st.info(data.get("summary", ""))
    for i, s in enumerate(data.get("suggestions", []), 1):
        st.markdown(f"**{i}. {s.get('title','')}**")
        st.markdown(f"- {s.get('detail','')}")
        st.markdown(f"- *Why:* {s.get('why','')}")
    if data.get("caution"):
        st.warning("Check locally: " + data["caution"])

    st.divider()
    st.subheader("Rate this answer (feedback checklist)")
    c1 = st.checkbox("Advice is specific to my region")
    c2 = st.checkbox("Each suggestion has a clear reason")
    c3 = st.checkbox("Language is simple enough")
    c4 = st.checkbox("Advice is safe and practical")
    c5 = st.checkbox("Matches what local experts say")
    if st.button("Submit feedback"):
        score = sum([c1, c2, c3, c4, c5])
        st.session_state.setdefault("feedback", []).append(score)
        st.success(f"Thanks! Score {score}/5 saved for this session.")
    if st.session_state.get("feedback"):
        st.bar_chart(pd.DataFrame({"score": st.session_state["feedback"]}))

st.caption("AI advice can be wrong. Always confirm with your local agriculture office before acting.")
