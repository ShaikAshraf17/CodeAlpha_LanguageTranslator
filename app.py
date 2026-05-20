import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import pyperclip
import os
from PIL import Image
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="LinguaAI Translator",
    page_icon="🌍",
    layout="centered",
    initial_sidebar_state="expanded"
)
logo = Image.open("assets/logo.png")
# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>
            .block-container {
    padding-top: 2rem;
}

.main {
    background-color: #0E1117;
}

.stTextArea textarea {
    background-color: #1E1E1E;
    color: white;
    border-radius: 12px;
    border: 1px solid #00ADB5;
}

.stSelectbox div {
    border-radius: 10px;
}

h1 {
    color: #00ADB5;
    text-align: center;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 30px;
}

.stButton button {
    background: linear-gradient(90deg, #00ADB5, #007BFF);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-size: 16px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.03);
    background: linear-gradient(90deg, #007BFF, #00ADB5);
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
col1, col2, col3 = st.columns([1,2,1])

with col2:
    st.image(logo, width=100)

st.markdown("""
<h1 style='text-align: center;
color: #00ADB5;
font-size: 48px;
font-weight: bold;'>
LinguaAI Translator
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style='text-align: center;
font-size: 20px;
color: gray;'>
Smart AI-Powered Language Translation System
</p>
""", unsafe_allow_html=True)

# =========================
# METRICS
# =========================
col1, col2, col3 = st.columns(3)

col1.metric("🌐 Languages", "10+")
col2.metric("⚡ Speed", "Fast")
col3.metric("🤖 AI Powered", "100%")

st.divider()

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# LANGUAGE OPTIONS
# =========================
languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar"
}

# =========================
# SIDEBAR
# =========================
st.sidebar.title("⚙️ Settings")

source_lang = st.sidebar.selectbox(
    "Source Language",
    list(languages.keys())
)

target_lang = st.sidebar.selectbox(
    "Target Language",
    list(languages.keys())[1:]
)

# =========================
# INPUT TEXT
# =========================
text = st.text_area(
    "Enter Text",
    height=170,
    placeholder="Enter text to translate into any language..."
)

# =========================
# TRANSLATE BUTTON
# =========================

col_btn1, col_btn2, col_btn3 = st.columns([1,2,1])

with col_btn2:
    translate_btn = st.button("🚀 Translate Now")

if translate_btn:

    if text.strip() != "":

        with st.spinner("Translating..."):

            translated_text = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.success("🎉 Translation Completed Successfully!")

            # =========================
            # OUTPUT SECTION
            # =========================
            st.subheader("🌐 Translated Output")

            st.markdown("""
            <div style="
            background-color:#1E1E1E;
            padding:15px;
            border-radius:12px;
            border:1px solid #00ADB5;
            margin-bottom:15px;
            ">
            </div>
            """, unsafe_allow_html=True)

            st.text_area(
                label="",
                value=translated_text,
                height=200
            )

            # =========================
            # COPY BUTTON
            # =========================
            if st.button("📋 Copy Translation"):
                pyperclip.copy(translated_text)
                st.success("Copied to Clipboard!")

            # =========================
            # VOICE FEATURE
            # =========================
            tts = gTTS(translated_text)
            tts.save("translated_voice.mp3")

            audio_file = open("translated_voice.mp3", "rb")
            st.audio(audio_file.read(), format="audio/mp3")

            # =========================
            # SAVE HISTORY
            # =========================
            with open("history/translations.txt", "a", encoding="utf-8") as file:
                file.write(
                    f"\n[{datetime.now()}]\n"
                    f"Input: {text}\n"
                    f"Output: {translated_text}\n"
                )

    else:
        st.warning("⚠️ Please enter some text.")

# =========================
# HISTORY SECTION
# =========================
st.divider()

st.subheader("📜 Translation History")

if os.path.exists("history/translations.txt"):

    with open("history/translations.txt", "r", encoding="utf-8") as file:
        history = file.read()

    st.text_area(
        "Previous Translations",
        history,
        height=200
    )

# =========================
# FOOTER
# =========================
st.markdown("""
<hr>
<div style='text-align:center; color:gray; padding:10px;'>

🌍 LinguaAI Translator <br>
Developed by <b>Ashraf Shaik</b> 🚀 <br><br>

AI-Powered Language Translation System

</div>
""", unsafe_allow_html=True)