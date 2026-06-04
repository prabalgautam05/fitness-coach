import streamlit as st
from chatbot import FitnessCoachChatbot
from config import SESSION_STATE_KEY

st.set_page_config(page_title="Fitness Coach", page_icon="💪")
st.title("Fitness Coach")

if SESSION_STATE_KEY not in st.session_state:
    st.session_state[SESSION_STATE_KEY] = []

chatbot = FitnessCoachChatbot()

with st.form(key="user_input_form", clear_on_submit=True):
    user_input = st.text_input(
        "Ask the coach anything about fitness, nutrition, or workouts:")
    submit = st.form_submit_button("Send")

if submit and user_input:
    response = chatbot.send_message(user_input)
    st.session_state[SESSION_STATE_KEY].append(
        {"user": user_input, "assistant": response})

for message in st.session_state[SESSION_STATE_KEY]:
    st.markdown(f"**You:** {message['user']}")
    st.markdown(f"**Coach:** {message['assistant']}")
