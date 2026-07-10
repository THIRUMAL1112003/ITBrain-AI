import streamlit as st


def initialize_session() -> None:
    """Initialize chat history for the current Streamlit session."""
    if "messages" not in st.session_state:
        st.session_state.messages = []


def get_messages() -> list[dict[str, str]]:
    """Return the current conversation history."""
    return st.session_state.messages


def add_message(role: str, content: str) -> None:
    """Add a message to the conversation history."""
    st.session_state.messages.append(
        {
            "role": role,
            "content": content,
        }
    )


def clear_messages() -> None:
    """Clear the current conversation."""
    st.session_state.messages = []