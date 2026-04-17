import streamlit as st
from dotenv import load_dotenv
import os
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Set page config
st.set_page_config(
    page_title="chatDEVE - AI Chatbot",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Add PWA meta tags
st.markdown("""
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta name="apple-mobile-web-app-title" content="chatDEVE">
    <link rel="manifest" href="/.streamlit/static/manifest.json">
    <link rel="apple-touch-icon" href="/.streamlit/static/icon-192.png">
""", unsafe_allow_html=True)

# Custom CSS for black and gold theme
st.markdown("""
    <style>
    /* Main background - pure black */
    .stApp {
        background-color: #000000 !important;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #000000 !important;
        border-right: 3px solid #FFD700;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #FFD700 !important;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
    }
    
    /* Text */
    p, div, span, label {
        color: #FFFFFF !important;
    }
    
    /* Chat messages */
    .stChatMessage {
        background-color: rgba(0, 0, 0, 0.7) !important;
        border: 2px solid #FFD700 !important;
        border-radius: 10px !important;
    }
    
    /* User message */
    [data-testid="stChatMessageContent"] {
        background-color: rgba(255, 215, 0, 0.1) !important;
    }
    
    /* Input box */
    .stChatInputContainer {
        border: 2px solid #FFD700 !important;
        background-color: #000000 !important;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%) !important;
        color: #000000 !important;
        border: none !important;
        font-weight: bold !important;
        border-radius: 5px !important;
    }
    
    .stButton button:hover {
        background: linear-gradient(90deg, #FFA500 0%, #FFD700 100%) !important;
        box-shadow: 0 0 15px #FFD700 !important;
    }
    
    /* Markdown in sidebar */
    [data-testid="stSidebar"] .stMarkdown {
        color: #FFD700 !important;
    }
    
    /* Divider */
    hr {
        border-color: #FFD700 !important;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #FFD700 !important;
    }
    
    /* Input text color */
    input {
        color: #FFD700 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("chatDEVE")
st.markdown("Powered by Llama 3.3 70B - Fast & Free!")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that provides clear and concise answers."},
                    *st.session_state.messages
                ],
                temperature=0.7,
                max_tokens=1024
            )
            
            assistant_message = response.choices[0].message.content
            st.markdown(assistant_message)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": assistant_message})

# Sidebar
with st.sidebar:
    st.header("Settings")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This chatbot uses Groq's API with the Llama 3.3 70B model.")
    st.markdown("**Features:**")
    st.markdown("- Lightning fast responses")
    st.markdown("- Completely free")
    st.markdown("- Powered by Llama 3.3 70B")
