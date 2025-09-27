# Install dependencies:
# pip install streamlit azure-ai-language-questionanswering

import streamlit as st
from azure.ai.language.questionanswering import QuestionAnsweringClient
from azure.core.credentials import AzureKeyCredential

# ====== CONFIGURATION ======
AZURE_ENDPOINT = "https://languagews11.cognitiveservices.azure.com/"
AZURE_KEY = "6GmvmMJPIqVsDRwFt40BffzpFRHUK6Foc9gI7dCAF0c7Qr9EVISUJQQJ99BIACYeBjFXJ3w3AAAaACOGORv4"
PROJECT_NAME = "AIchatbot"
DEPLOYMENT_NAME = "production"
# ===========================

# Initialize Azure client
client = QuestionAnsweringClient(
    endpoint=AZURE_ENDPOINT,
    credential=AzureKeyCredential(AZURE_KEY)
)

# Page setup
st.set_page_config(page_title="Azure QA Chatbot", page_icon="💬", layout="centered")

# ===========================
# 🔹 Custom CSS Styling
# ===========================
st.markdown(
    """
    <style>
    .chat-container {
        max-width: 700px;
        margin: auto;
        padding: 20px;
    }
    .user-msg {
        background-color: #0078D7;
        color: white;
        padding: 12px 16px;
        border-radius: 18px 18px 0 18px;
        margin: 8px 0;
        max-width: 75%;
        float: right;
        clear: both;
        font-size: 15px;
    }
    .bot-msg {
        background-color: #E5E5EA;
        color: black;
        padding: 12px 16px;
        border-radius: 18px 18px 18px 0;
        margin: 8px 0;
        max-width: 75%;
        float: left;
        clear: both;
        font-size: 15px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.title("💬 Azure Knowledge Base Chatbot")
st.caption("Ask me anything from my knowledge base 🚀")

# ----------------------------
# 🔹 Initialize Chat History
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# 🔹 Chat Display
# ----------------------------
with st.container():
    st.markdown("<div class='chat-container'>", unsafe_allow_html=True)
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"<div class='user-msg'>🧑 {msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='bot-msg'>🤖 {msg['content']}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# 🔹 User Input Box
# ----------------------------
if prompt := st.chat_input("Type your question here..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Query Azure QA
    try:
        response = client.get_answers(
            question=prompt,
            project_name=PROJECT_NAME,
            deployment_name=DEPLOYMENT_NAME
        )
        if response.answers:
            answer = response.answers[0].answer
        else:
            answer = "I couldn’t find an answer to that."
    except Exception as e:
        answer = f"⚠️ Error: {e}"

    # Add bot message
    st.session_state.messages.append({"role": "bot", "content": answer})

    # Rerun to refresh chat
    st.experimental_rerun()
