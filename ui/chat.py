import streamlit as st

from core.session import add_message, get_messages
from services.orchestrator import AIOrchestrator


orchestrator = AIOrchestrator()


def render_chat() -> None:
    """Render the chat interface."""

    messages = get_messages()

    if not messages:
        st.title("🧠 ITBrain AI")
        st.write(
            "Welcome! Describe your IT issue below and I'll help you troubleshoot it."
        )

    # Display chat history
    for message in messages:
        avatar = "👤" if message["role"] == "user" else "🧠"

        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    # Chat input
    user_message = st.chat_input("Describe your IT issue...")

    if not user_message:
        return

    # Save user message
    add_message("user", user_message)

    with st.chat_message("user", avatar="👤"):
        st.markdown(user_message)

    with st.chat_message("assistant", avatar="🧠"):
        with st.spinner("ITBrain AI is analyzing your issue..."):

            response = orchestrator.diagnose(get_messages())

            st.markdown(response)

    # Save AI response
    add_message("assistant", response)