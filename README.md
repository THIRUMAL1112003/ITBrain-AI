# ITBrain AI

ITBrain AI is a local AI-powered IT support assistant designed to behave like
a professional Level 2 IT Support Engineer.

The application runs locally using Streamlit, Ollama, and the Qwen2.5 7B
language model.

## Current MVP Capabilities

- Accepts IT support questions through a Streamlit interface
- Communicates directly with the local Ollama REST API
- Produces structured troubleshooting guidance
- Suggests PowerShell commands when appropriate
- Identifies when escalation may be required
- Operates locally without sending support questions to a cloud AI provider

## Supported Areas

- Windows 10 and Windows 11
- Microsoft 365
- Microsoft Azure
- Active Directory
- Microsoft Entra ID
- Networking
- Endpoint security
- Cybersecurity fundamentals
- PowerShell troubleshooting

## Technology Stack

- Python 3.12
- Streamlit
- Requests
- Ollama
- Qwen2.5 7B

## Prerequisites

The following software must already be installed:

- Python 3.12
- Git
- Ollama
- Qwen2.5 7B

Verify the model with:

```powershell
ollama list