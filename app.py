import streamlit as st

from core.session import initialize_session
from ui.chat import render_chat
from ui.sidebar import render_sidebar


def main() -> None:
    """Start the ITBrain AI application."""

    st.set_page_config(
        page_title="ITBrain AI",
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    initialize_session()

    workspace = render_sidebar()

    if workspace == "Diagnose":
        render_chat()
    else:
        st.title(workspace)
        st.info("This workspace is coming soon.")


if __name__ == "__main__":
    main()