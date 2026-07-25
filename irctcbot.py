import streamlit as st
from google import genai

st.set_page_config(page_title="IRCTC Customer Care Chatbot", page_icon="🚆")
st.title("🚆 IRCTC Customer Care Chatbot")

# ---------- API KEY ----------
API_KEY = st.secrets["GEMINI_API_KEY"]  # <-- paste your API key here

# ---------- LOAD KB ----------
with open("irctc document.txt", "r") as f:
    kb = f.read()

# ---------- SYSTEM PROMPT ----------
prompt = f"""
you are IRCTC Customer care executive your job is to provide answers to the questions asked by the customers,
you should answerr in polite manner, if there is any questions out of the kb say you did not have that info, only refer the kb and provide the answers




{kb}
"""

model = 'gemini-flash-latest'

# ---------- INIT CLIENT + CHAT SESSION (only once, not on every rerun) ----------
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=API_KEY)

if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(
        model=model,
        config={
            'system_instruction': prompt
        }
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- DISPLAY CHAT HISTORY ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- CHAT INPUT ----------
user_input = st.chat_input("Ask your IRCTC query...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    response = st.session_state.chat.send_message(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response.text})
    with st.chat_message("assistant"):
        st.markdown(response.text)
