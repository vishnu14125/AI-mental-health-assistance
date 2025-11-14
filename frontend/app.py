import streamlit as st
import requests
from PIL import Image
import os

# --- Page Setup ---
st.set_page_config(
    page_title="MindCare – AI Mental Health Chat Companion",
    page_icon="💚",
    layout="centered"
)

# --- CSS Styling ---
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #d3f8e2, #e4c1f9, #f694c1, #ede7b1);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
    font-family: 'Segoe UI', sans-serif;
}
@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
.chat-container {
    max-height: 60vh;
    overflow-y: auto;
    padding: 10px;
    display: flex;
    flex-direction: column;
}
.chat-bubble-user {
    background-color: #DCF8C6;
    color: black;
    padding: 12px;
    border-radius: 20px 20px 0px 20px;
    margin: 6px 0;
    max-width: 70%;
    align-self: flex-end;
    box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
}
.chat-bubble-bot {
    background-color: #ffffffcc;
    color: #222;
    padding: 12px;
    border-radius: 20px 20px 20px 0px;
    margin: 6px 0;
    max-width: 70%;
    align-self: flex-start;
    box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
}
.main-title {
    text-align: center;
    font-size: 32px;
    font-weight: bold;
    color: #333;
    margin-bottom: 4px;
}
.tagline {
    text-align: center;
    color: #444;
    font-style: italic;
    margin-bottom: 20px;
}
.footer {
    text-align: center;
    font-size: 12px;
    color: #666;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# --- Header ---
logo_path = "assets/logo.png"
if os.path.exists(logo_path):
    logo = Image.open(logo_path)
    st.image(logo, width=100)

st.markdown('<div class="main-title">💬 MindCare – AI Chat Companion</div>', unsafe_allow_html=True)
st.markdown('<div class="tagline">Your empathetic assistant for emotional well-being 🌿</div>', unsafe_allow_html=True)
st.markdown("---")

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Chat Display ---
st.markdown('<div class="chat-container">', unsafe_allow_html=True)
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="chat-bubble-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-bubble-bot">🤖 {msg["content"]}</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- Input field ---
user_input = st.text_input("Type your message here...", key="input_text")

if st.button("Send 💌"):
    if user_input.strip():
        st.session_state.messages.append({"role": "user", "content": user_input})
        try:
            response = requests.post("http://localhost:5000/analyze", json={"text": user_input})
            if response.status_code == 200:
                data = response.json()
                bot_reply = f"**Emotion:** {data['emotion'].capitalize()} 😇\n**Suggestion:** {data.get('suggestion', 'Try some breathing exercises')}"
            else:
                bot_reply = "⚠️ Backend error."
        except:
            bot_reply = "❌ Cannot connect to backend."

        st.session_state.messages.append({"role": "bot", "content": bot_reply})
        st.experimental_rerun()

# --- Footer ---
st.markdown('<div class="footer">Built with ❤️ using Streamlit – Team MindCare</div>', unsafe_allow_html=True)
