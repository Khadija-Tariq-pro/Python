# Install dependencies first:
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


st.set_page_config(page_title="My Azure QA Chatbot", page_icon="💬")
st.title("💬 My Azure Knowledge Base Chatbot")

# ----------------------------
# 🔹 Initialize Chat History
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# 🔹 Display Chat History
# ----------------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"**🧑 You:** {msg['content']}")
    else:
        st.markdown(f"**🤖 Bot:** {msg['content']}")

# ----------------------------
# 🔹 User Input + Send Button
# ----------------------------
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Ask me something:", key="input")
    send_button = st.form_submit_button("Send")

# 🔹 Process User Message
# ----------------------------
if send_button and user_input.strip():
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Query Azure QA
    response = client.get_answers(
        question=user_input,
        project_name=PROJECT_NAME,
        deployment_name=DEPLOYMENT_NAME
    )
    # Get answer or fallback
    if response.answers:
        answer = response.answers[0].answer
    else:
        answer = "I couldn't find an answer to that."

    # Add bot message to history
    st.session_state.messages.append({"role": "bot", "content": answer})

    # Force UI refresh to show new messages
    st.rerun()




