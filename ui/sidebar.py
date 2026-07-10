import streamlit as st

from core.session import clear_messages


def render_sidebar() -> str:
    """Render the application sidebar and return the selected workspace."""

    with st.sidebar:
        st.title("🧠 ITBrain AI")

        st.caption(
            "Local AI workspace for IT troubleshooting and support."
        )

        st.button(
            "＋ New Conversation",
            on_click=clear_messages,
            use_container_width=True,
            type="primary",
        )

        st.divider()

        st.subheader("Workspace")

        workspace = st.radio(
            "Choose a workspace",
            options=[
                "Diagnose",
                "Log Analysis",
                "Screenshot Analysis",
                "PowerShell Assistant",
                "Knowledge Base",
                "Ticket Assistant",
            ],
            index=0,
            label_visibility="collapsed",
        )

        st.divider()

        st.subheader("Support Mode")

        st.selectbox(
            "Select support area",
            options=[
                "General IT",
                "Windows",
                "Microsoft 365",
                "Azure",
                "Networking",
                "Security",
            ],
            index=0,
        )

        st.divider()

        st.caption(
            "ITBrain AI can make mistakes. Review commands and system changes "
            "before applying them in production environments."
        )

    return workspace