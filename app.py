import streamlit as st
from core.analyzer import analyze_brand
from core.generator import generate_tweets
import google.api_core.exceptions

st.set_page_config(page_title="Tweet Genius", page_icon="🐦", layout="wide")

# --- Sidebar ---
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    
    if st.button("Reset Session", key="sidebar_reset_btn"):
        st.session_state.clear()
        st.rerun()

st.title("🐦 Tweet Genius")

# --- Main Logic ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Brand Input")
    brand_input = st.text_area("Describe your brand:", height=150)
    
    if st.button("Step 1: Analyze Voice", key="analyze_btn"):
        if not api_key:
            st.error("Please enter an API Key in the sidebar.")
        elif not brand_input:
            st.warning("Please describe your brand first.")
        else:
            with st.spinner("Analyzing brand DNA..."):
                # --- FORCE DELETE OLD DATA ---
                if 'tweets' in st.session_state:
                    del st.session_state['tweets']
                if 'analysis' in st.session_state:
                    del st.session_state['analysis']
                
                st.session_state['analysis'] = analyze_brand(brand_input, api_key)
                st.rerun()

with col2:
    st.subheader("2. Strategy & Generation")
    
    if 'analysis' in st.session_state:
        st.success("✅ Brand Analysis Ready")
        st.info(st.session_state['analysis'])
        
        if st.button("Step 2: Generate 10-Tweet Mix", key="gen_tweets_btn"):
            with st.spinner("Drafting tweets..."):
                try:
                    # Clear any "ghost" tweets before calling API
                    if 'tweets' in st.session_state:
                        del st.session_state['tweets']
                        
                    result = generate_tweets(st.session_state['analysis'], api_key)
                    st.session_state['tweets'] = result
                except google.api_core.exceptions.ResourceExhausted:
                    st.error("❌ API Quota Exceeded (20/20). Please wait or use a new key.")
                except Exception as e:
                    st.error(f"❌ An error occurred: {e}")
    else:
        st.warning("Complete Step 1 to unlock tweet generation.")

# --- Results Section ---
if 'tweets' in st.session_state:
    st.divider()
    st.subheader("🚀 Your Custom Tweet Mix")
    
    tweets_data = st.session_state['tweets']
    
    if isinstance(tweets_data, list):
        for i, tweet in enumerate(tweets_data):
            with st.container(border=True):
                st.write(f"**Tweet {i+1}**")
                st.code(tweet, language=None)
    else:
        # If it returned a string error instead of a list
        st.error(tweets_data)