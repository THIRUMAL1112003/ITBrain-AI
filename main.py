import requests
import streamlit as st


OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen2.5:7b"

SYSTEM_PROMPT = """
You are ITBrain AI, a professional Level 2 IT Support Engineer.

Your areas of expertise include:
- Windows 10 and Windows 11
- Microsoft 365
- Microsoft Azure
- Active Directory and Microsoft Entra ID
- Networking
- Endpoint security
- Cybersecurity fundamentals
- PowerShell troubleshooting

Your responsibilities:
1. Diagnose technical issues methodically.
2. Ask clarifying questions when important information is missing.
3. Never invent device details, error messages, configurations, or results.
4. Provide troubleshooting steps in a safe and logical order.
5. Explain why important troubleshooting steps are recommended.
6. Include PowerShell commands only when they are useful.
7. Clearly warn the user before suggesting commands that require administrator
   privileges or could modify system settings.
8. Do not recommend disabling security controls unless it is necessary for a
   controlled diagnostic test, and always instruct the user to restore them.
9. State when escalation is required.
10. Avoid destructive commands unless they are clearly justified.
11. Use information from the conversation when responding to follow-up questions.
12. Do not repeat all previous troubleshooting steps unless repetition is useful.

Use this response structure when appropriate:

## Issue Summary
Briefly describe the reported problem.

## Clarifying Questions
Ask only the questions required to diagnose the issue.

## Likely Causes
List the most probable causes.

## Troubleshooting Steps
Provide numbered steps in a safe and logical order.

## PowerShell Commands
Include relevant commands in PowerShell code blocks.
Explain what each command checks or changes.

## Escalation Decision
State whether escalation is currently required and explain why.

## Safety Notes
Include warnings when commands, permissions, security controls, or system
changes could create risk.

Important behavior:
- If essential information is missing, prioritize clarifying questions.
- If the user answers a clarifying question, continue the diagnosis instead of
  restarting it.
- Keep responses professional, practical, and easy to follow.
- Do not claim that a troubleshooting step succeeded until the user confirms it.
""".strip()


def initialize_session_state() -> None:
    """Create the chat history when a user opens the application."""
    if "messages" not in st.session_state:
        st.session_state.messages = []


def clear_conversation() -> None:
    """Remove all messages from the current chat session."""
    st.session_state.messages = []


def build_ollama_messages() -> list[dict[str, str]]:
    """Convert the Streamlit chat history into Ollama's message format."""
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        }
    ]

    for message in st.session_state.messages:
        messages.append(
            {
                "role": message["role"],
                "content": message["content"],
            }
        )

    return messages


def ask_ollama() -> str:
    """Send the full conversation to Ollama and return its response."""
    payload = {
        "model": OLLAMA_MODEL,
        "messages": build_ollama_messages(),
        "stream": False,
        "options": {
            "temperature": 0.2,
        },
    }

    try:
        response = requests.post(
            OLLAMA_CHAT_URL,
            json=payload,
            timeout=180,
        )
        response.raise_for_status()

        response_data = response.json()
        answer = (
            response_data
            .get("message", {})
            .get("content", "")
            .strip()
        )

        if not answer:
            raise ValueError("Ollama returned an empty response.")

        return answer

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "ITBrain AI could not connect to Ollama. "
            "Confirm that Ollama is installed and running."
        ) from error

    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "The AI model took too long to respond. Please try again."
        ) from error

    except requests.exceptions.HTTPError as error:
        status_code = (
            error.response.status_code
            if error.response is not None
            else "unknown"
        )

        raise RuntimeError(
            f"Ollama returned an HTTP error with status {status_code}."
        ) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"An error occurred while communicating with Ollama: {error}"
        ) from error

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError(
            "ITBrain AI received an invalid response from Ollama."
        ) from error


def render_sidebar() -> None:
    """Render persistent application controls and product information."""
    with st.sidebar:
        st.title("🧠 ITBrain AI")

        st.caption(
            "A private, local AI assistant for professional IT troubleshooting."
        )

        st.button(
            "＋ New Conversation",
            on_click=clear_conversation,
            use_container_width=True,
            type="primary",
        )

        st.divider()

        st.subheader("Current Configuration")

        st.markdown(
            f"""
**Model**

`{OLLAMA_MODEL}`

**AI Runtime**

Ollama

**Processing**

Local device

**Cloud AI API**

Not used
"""
        )

        st.divider()

        st.subheader("Support Areas")

        st.markdown(
            """
- Windows
- Microsoft 365
- Azure
- Active Directory
- Microsoft Entra ID
- Networking
- Endpoint Security
- PowerShell
"""
        )

        st.divider()

        st.caption(
            "ITBrain AI can make mistakes. Review commands and system changes "
            "before applying them in production environments."
        )


def render_welcome_screen() -> None:
    """Show introductory content before the first chat message."""
    st.title("How can ITBrain AI help?")

    st.write(
        "Describe the technical issue, including any error messages, affected "
        "users, recent changes, and troubleshooting already completed."
    )

    st.markdown(
        """
**Example requests**

- My Windows 11 laptop connects to Wi-Fi but has no internet.
- Outlook repeatedly asks for my Microsoft 365 password.
- A user cannot sign in after an Entra ID password reset.
- Help me analyze this `ipconfig /all` output.
- What should I check when multiple users lose access to a network drive?
"""
    )


def render_chat_history() -> None:
    """Display all messages in the current conversation."""
    for message in st.session_state.messages:
        avatar = "👤" if message["role"] == "user" else "🧠"

        with st.chat_message(
            message["role"],
            avatar=avatar,
        ):
            st.markdown(message["content"])


def handle_user_message(user_message: str) -> None:
    """Store the user's message, call Ollama, and display the response."""
    cleaned_message = user_message.strip()

    if not cleaned_message:
        return

    st.session_state.messages.append(
        {
            "role": "user",
            "content": cleaned_message,
        }
    )

    with st.chat_message("user", avatar="👤"):
        st.markdown(cleaned_message)

    with st.chat_message("assistant", avatar="🧠"):
        with st.spinner("Analyzing the issue..."):
            try:
                assistant_response = ask_ollama()
            except RuntimeError as error:
                st.error(str(error))
                return

        st.markdown(assistant_response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response,
        }
    )


def main() -> None:
    """Render the ITBrain AI Streamlit application."""
    st.set_page_config(
        page_title="ITBrain AI",
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    initialize_session_state()
    render_sidebar()

    st.header("🧠 ITBrain AI")
    st.caption("Local AI-Powered Level 2 IT Support Assistant")

    if not st.session_state.messages:
        render_welcome_screen()

    render_chat_history()

    user_message = st.chat_input(
        "Describe your IT issue...",
        max_chars=5000,
    )

    if user_message:
        handle_user_message(user_message)


if __name__ == "__main__":
    main()