import streamlit as st
import time
from transformers import pipeline

# --- Configuration & Safety ---
EMERGENCY_KEYWORDS = ['chest pain', 'suicide', 'cannot breathe', 'shortness of breath', 'bleeding', 'unconscious']
DISCLAIMER = "⚠️ *Disclaimer: I am an AI, not a doctor. This is not medical advice. If you are experiencing a medical emergency, call 911 or your local emergency services immediately.*"

# Knowledge base for simple queries
HEALTH_TIPS = {
    "sleep": "To improve sleep, try maintaining a consistent schedule, reducing blue light 1 hour before bed, and keeping your room cool (around 18°C).",
    "cold": "Common cold symptoms include a runny nose and cough. Focus on rest, hydration, and over-the-counter relief if appropriate.",
    "stress": "For stress management, try the 4-7-8 breathing technique: inhale for 4s, hold for 7s, exhale for 8s."
}

# --- UI Setup ---
st.set_page_config(page_title="WellnessBot", page_icon="🏥")

# Custom CSS for the "Calm" aesthetic
st.markdown("""
    <style>
    .stApp { background-color: #f0f4f8; }
    .stChatMessage { border-radius: 15px; }
    .stButton>button { border-radius: 20px; background-color: #6cace4; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏥 WellnessBot")
st.caption("Empathetic, professional health support")

# Initialize chat history & state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "symptom_step" not in st.session_state:
    st.session_state.symptom_step = 0

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Chat Logic ---
if prompt := st.chat_input("How can I help you today?"):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        user_input = prompt.lower()

        # 1. EMERGENCY TRIGGER
        if any(keyword in user_input for keyword in EMERGENCY_KEYWORDS):
            full_response = "🚨 **EMERGENCY DETECTED:** Please stop using this chat and call 911 or your local emergency services immediately. Your safety is the priority."
        
        # 2. SYMPTOM CHECKER FLOW
        elif "symptom" in user_input or st.session_state.symptom_step > 0:
            if st.session_state.symptom_step == 0:
                full_response = "I can help you look into that. To start, how long have you been feeling this way?"
                st.session_state.symptom_step = 1
            elif st.session_state.symptom_step == 1:
                full_response = "Got it. Are you currently experiencing a fever, dizziness, or sharp pain?"
                st.session_state.symptom_step = 2
            else:
                full_response = "Thank you for the information. You should monitor these symptoms closely. If they worsen or don't improve within 48 hours, please consult a medical professional."
                st.session_state.symptom_step = 0 # Reset
            full_response += f"\n\n{DISCLAIMER}"

        # 3. KNOWLEDGE BASE
        elif any(key in user_input for key in HEALTH_TIPS):
            for key in HEALTH_TIPS:
                if key in user_input:
                    full_response = f"{HEALTH_TIPS[key]}\n\n{DISCLAIMER}"
        
        # 4. DEFAULT
        else:
            full_response = f"I'm here to provide wellness tips (like sleep or stress) or run a basic symptom check. What's on your mind?\n\n{DISCLAIMER}"

        # Simulate "typing" effect
        for chunk in full_response.split():
            response_placeholder.markdown(full_response + "▌")
            time.sleep(0.05)
        response_placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})