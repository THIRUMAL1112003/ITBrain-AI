from ai.client import ask_ollama


class AIOrchestrator:
    """
    Central AI Orchestrator.

    Currently:
    - Routes all requests to the general IT Troubleshooter.

    Future:
    - Detect user intent.
    - Select the appropriate AI workspace.
    - Retrieve knowledge (RAG).
    - Route to Log Analysis.
    - Route to Screenshot Analysis.
    - Route to PowerShell Assistant.
    - Route to Ticket Assistant.
    """

    def diagnose(self, messages: list[dict[str, str]]) -> str:
        """
        Handle IT troubleshooting requests.
        """
        return ask_ollama(messages)