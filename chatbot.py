import streamlit as st
import pandas as pd

st.set_page_config(page_title="Medical AI Advisor", page_icon="🩺")
st.title("🩺 Medical AI Advisor")

@st.cache_data
def load_data():
    try:
        # 1. Load File 1 & Rename columns to a standard format
        df1 = pd.read_csv('data/ai-medical-chatbot.csv')
        df1 = df1.rename(columns={'Description': 'question', 'Doctor': 'answer'})
        
        # 2. Load File 2 & Rename columns (MedQuad usually has 'question' and 'answer')
        df2 = pd.read_csv('data/medquad.csv')
        # If your MedQuad columns are different, rename them here:
        # df2 = df2.rename(columns={'old_q': 'question', 'old_a': 'answer'})
        
        # 3. Combine them using only the standardized columns
        combined_df = pd.concat([df1[['question', 'answer']], df2[['question', 'answer']]], ignore_index=True)
        
        # Clean up: Remove empty rows or trailing spaces
        combined_df = combined_df.dropna(subset=['question', 'answer'])
        combined_df['question'] = combined_df['question'].str.strip()
        
        return combined_df
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        return None

df = load_data()

# 3. Health Advice Logic (Updated to use standardized column names)
def get_health_advice(user_query, dataframe):
    if dataframe is None:
        return "System error: Database not loaded."
    
    user_query = user_query.lower()
    
    # We search 'question' and return 'answer'
    match = dataframe[dataframe['question'].str.contains(user_query, case=False, na=False)]
    
    if not match.empty:
        return match['answer'].values[0]
    else:
        return "I'm sorry, I don't have advice on that specific topic yet. Please consult a doctor."

# --- 4. Chat UI (Same as before) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Describe your symptoms..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = get_health_advice(prompt, df)
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

st.sidebar.warning("⚠️ **Disclaimer**: This is a demo. Always seek professional medical advice.")