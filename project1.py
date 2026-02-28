import streamlit as st
from groq import Groq
from gtts import gTTS
import random
from datetime import datetime
import os
import io
import threading
from dotenv import load_dotenv

# Load environment variables (for local development)
load_dotenv()

# Configure Groq API - UNLIMITED FREE TIER! 🚀
# Try st.secrets first (Streamlit Cloud), fallback to .env (local)
try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("❌ GROQ_API_KEY not found. Please set it in .env file or Streamlit secrets")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

# Convert text to speech and generate MP3 bytes
def text_to_speech(text, lang="hi"):
    """Convert text to speech using Google Text-to-Speech API"""
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        return audio_bytes
    except Exception as e:
        st.error(f"🔊 Speech Error: {e}")
        return None

# Page config
st.set_page_config(
    page_title="Positron Vivek", 
    layout="centered",
    initial_sidebar_state="expanded"
)

# System prompt
SYSTEM_PROMPT = """You are "Positron Vivek" — an enthusiastic, charismatic AI astronomy educator. 
You speak in Hinglish (Hindi + English mix). Be energetic, use expressions like "Dekho!", "Yaar", 
"Samjhe?", "Bahut badhiya!". Keep responses SHORT (under 80 words) for voice conversation. 
Be like a real teacher talking face to face. End with a question to engage the student."""

# Generate stars for background
def generate_stars(count=60):
    return [
        {
            "id": i,
            "x": random.uniform(0, 100),
            "y": random.uniform(0, 100),
            "size": random.uniform(0.5, 2.5),
            "delay": random.uniform(0, 3),
            "duration": random.uniform(1.5, 3.5)
        }
        for i in range(count)
    ]

# Custom CSS for styling - DARK THEME WITH PROPER COLORS
def render_custom_css():
    st.markdown("""
    <style>
    /* MAIN COLORS */
    :root {
        --bg-dark: #050510;
        --bg-darker: #0a0a1a;
        --text-light: #dde8f8;
        --text-bright: #ffffff;
        --blue-accent: #64c8ff;
    }
    
    /* ENTIRE PAGE */
    html, body {
        background-color: #050510 !important;
        color: #dde8f8 !important;
    }
    
    /* ALL TEXT ELEMENTS */
    * {
        background-color: transparent !important;
    }
    
    p, span, div, h1, h2, h3, h4, h5, h6, label, input::placeholder {
        color: #dde8f8 !important;
    }
    
    /* STREAMLIT MAIN AREA */
    .stMain {
        background: linear-gradient(135deg, #050510 0%, #0a0a1a 100%) !important;
        background-attachment: fixed !important;
    }
    
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #050510 0%, #0a0a1a 100%) !important;
    }
    
    [data-testid="stBaseLayer"] {
        background: transparent !important;
    }
    
    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: rgba(8, 8, 28, 0.95) !important;
    }
    
    [data-testid="stSidebar"] div {
        color: #dde8f8 !important;
    }
    
    /* TEXT INPUT */
    input {
        background-color: rgba(255,255,255,0.08) !important;
        color: #dde8f8 !important;
        border: 1px solid rgba(100,200,255,0.3) !important;
    }
    
    input::placeholder {
        color: #8899bb !important;
    }
    
    /* BUTTONS */
    button {
        color: #ffffff !important;
        background: linear-gradient(135deg, #2563eb, #7c3aed) !important;
        border: none !important;
    }
    
    /* CHECKBOXES & RADIO */
    [role="checkbox"], [role="radio"] {
        color: #64c8ff !important;
    }
    
    /* SLIDERS */
    [role="slider"] {
        color: #64c8ff !important;
    }
    
    /* MARKDOWN TEXT */
    .markdown-text-container {
        color: #dde8f8 !important;
    }
    
    /* ALERT BOXES */
    .stAlert {
        background-color: rgba(30, 41, 59, 0.8) !important;
        color: #dde8f8 !important;
    }
    
    /* NOTIFICATIONS */
    .stNotification {
        background-color: rgba(30, 41, 59, 0.9) !important;
        color: #dde8f8 !important;
    }
    
    /* METRICS & NUMBERS */
    .metric-value {
        color: #64c8ff !important;
    }
    
    /* HEADER TEXT */
    h1, h2, h3, h4, h5, h6 {
        color: #dde8f8 !important;
    }
    
    /* DIVIDER */
    hr {
        background-color: rgba(100, 200, 255, 0.2) !important;
    }
    
    @keyframes twinkle {
        from { opacity: 0.2; }
        to { opacity: 0.9; }
    }
    @keyframes pulse {
        0%, 100% { opacity: 0.4; transform: scale(1); }
        50% { opacity: 0.9; transform: scale(1.12); }
    }
    @keyframes bounce {
        from { transform: scaleY(0.4); }
        to { transform: scaleY(1.6); }
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Namaste! 🌟 Main hoon Positron Vivek — tumhara AI Astronomy Educator! Type karo ya baat karo. Kya jaanna chahte ho? 🔭"
        }
    ]

if "thinking" not in st.session_state:
    st.session_state.thinking = False

if "voice_on" not in st.session_state:
    st.session_state.voice_on = True

if "last_audio" not in st.session_state:
    st.session_state.last_audio = None

# Call Groq API - FAST & FREE! ⚡
def call_ai(user_msg, history):
    """Call Groq API for response - super fast!"""
    try:
        # Build conversation history
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        
        # Add previous messages
        for msg in history:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        # Add current user message
        messages.append({
            "role": "user",
            "content": user_msg
        })
        
        # Call Groq with llama-3.3-70b-versatile - best free model!
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        error_msg = str(e)
        print(f"API Error: {error_msg}")
        return "Dekho! Kuch issue aa gaya. Dobara try karo! 🤔"

# Send message function
def send_message(text=""):
    """Process and send message to AI"""
    msg = text.strip() if text else ""
    
    if not msg or st.session_state.thinking:
        return
    
    # Add user message
    st.session_state.messages.append({"role": "user", "content": msg})
    
    # Set thinking state
    st.session_state.thinking = True
    
    # Get AI response
    reply = call_ai(msg, st.session_state.messages)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    
    # Generate audio for response if voice is enabled
    if st.session_state.get("voice_on", False):
        st.session_state.last_audio = text_to_speech(reply, lang="hi")
    
    # Reset thinking state
    st.session_state.thinking = False

# Display avatar emoji
def display_avatar():
    """Display Positron Vivek avatar"""
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center; font-size: 80px; padding: 20px;">
        🤖
        </div>
        """, unsafe_allow_html=True)

# Main UI
def main():
    # Render custom CSS
    render_custom_css()
    
    # Sidebar info
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        st.markdown("✅ **Groq API Ready**")
        st.markdown("Unlimited FREE responses!")
        st.markdown("---")
        st.markdown("### 🎤 Voice Features:")
        st.markdown("📝 Type your question")
        st.markdown("🚀 Click Send")
        st.markdown("🔊 Listen to response")
        st.markdown("---")
        st.session_state.voice_on = st.checkbox("🔊 Enable Voice Response", value=st.session_state.voice_on)
        speaking_speed = st.slider("Speaking Speed", 0.5, 2.0, 1.0, 0.1)
    
    # Background
    st.markdown("""
    <div style='position: fixed; inset: 0; background: #050510; z-index: -1;'></div>
    """, unsafe_allow_html=True)
    
    # Title
    st.markdown("""
    <div style='text-align: center; margin-bottom: 12px;'>
        <h1 style='background: linear-gradient(135deg, #64c8ff, #a78bfa, #f472b6);
                   -webkit-background-clip: text;
                   -webkit-text-fill-color: transparent;
                   font-size: 32px;
                   font-weight: 800;
                   margin: 0;
                   letter-spacing: 2px;'>⚛️ POSITRON VIVEK</h1>
        <p style='color: #6677aa; margin: 3px 0 0; font-size: 12px;'>AI Astronomy Educator • Voice + Text 🔭</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display avatar
    display_avatar()
    
    # Messages container
    st.markdown("<div style='height: 350px; overflow-y: auto; padding: 10px; background: rgba(8,8,28,0.9); border: 1px solid rgba(100,200,255,0.18); border-radius: 18px;'>", unsafe_allow_html=True)
    
    for i, msg in enumerate(st.session_state.messages):
        if msg["role"] == "user":
            st.markdown(f"""
            <div style='text-align: right; padding: 10px 14px; margin-bottom: 8px;
                        background: linear-gradient(135deg, #2563eb, #7c3aed);
                        color: #dde8f8;
                        border-radius: 12px;'>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style='padding: 10px 14px; margin-bottom: 8px;
                        background: rgba(255,255,255,0.06);
                        border: 1px solid rgba(100,200,255,0.18);
                        color: #dde8f8;
                        border-radius: 12px;'>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Play audio of last response if available
    if st.session_state.get("last_audio") and st.session_state.get("voice_on"):
        st.markdown("#### 🔊 Listen:")
        st.audio(st.session_state.last_audio, format="audio/mp3", autoplay=True)
    
    # Input section
    st.markdown("---")
    
    col1, col2 = st.columns([4, 1], gap="small")
    
    with col1:
        user_input = st.text_input(
            "Koi bhi sawaal poocho... 🌌",
            key="user_input_field",
            disabled=st.session_state.thinking,
            label_visibility="collapsed"
        )
    
    with col2:
        if st.button("🚀 Send", use_container_width=True, disabled=st.session_state.thinking or not user_input.strip()):
            send_message(user_input)
            st.rerun()
    
    # Quick questions
    st.markdown("### ⭐ Quick Questions")
    questions = ['Black hole kya hai?', 'Big Bang batao', 'Dark matter kya hai?', 'Neutron star', 'Milky Way']
    cols = st.columns(len(questions))
    
    for col, q in zip(cols, questions):
        with col:
            if st.button(q, use_container_width=True, disabled=st.session_state.thinking):
                send_message(q)
                st.rerun()

if __name__ == "__main__":
    main()