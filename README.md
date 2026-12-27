# AI Personal Assistant | AI Agents & Workflow Automation

An AI-powered personal assistant built using Python, Streamlit, and n8n to enable intelligent conversations and automated workflows through AI Agents.

## Project Overview

The AI Personal Assistant combines conversational AI with workflow automation. It allows users to interact with an AI assistant and trigger automated workflows through webhook integrations.

The project demonstrates how AI Agents and automation workflows can work together to reduce repetitive tasks and improve productivity.

## Key Features

- **AI-Powered Conversations:** Interact with an AI assistant through a Streamlit interface.
- **AI Agent Integration:** Connect AI Agents with external tools and workflows.
- **n8n Workflow Automation:** Automate tasks using visual workflows.
- **Webhook Integration:** Connect Python applications with n8n workflows.
- **Workflow Execution:** Trigger automation workflows from the application.
- **Interactive Interface:** Simple and user-friendly Streamlit application.

## Application Screenshots

### AI Assistant Interface

![AI Assistant Chat](image/Chat.png)

### n8n AI Agent Workflow

![AI Agent Workflow](image/WorkFlow.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Frontend interface |
| n8n | Workflow automation |
| AI Agents | Intelligent task execution |
| Webhooks | Application-workflow communication |
| Git & GitHub | Version control |

## Project Architecture

1. User interacts with the Streamlit application.
2. Python handles user input and application logic.
3. The application communicates with n8n through webhooks.
4. n8n executes the configured automation workflow.
5. AI Agent processes the task using its configured model and tools.
6. Workflow results are returned to the application.

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/akashkashyap000/AI-personal-assistant.git
```

### 2. Navigate to the project directory

```bash
cd AI-personal-assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Configure the required API credentials and webhook URL locally. Never commit API keys or secrets to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

## Future Improvements

- Add more AI Agent tools and integrations.
- Implement multi-step automation workflows.
- Improve error handling and logging.
- Add authentication and access control.
- Deploy the application to a cloud platform.

## Author

**Akash Kashyap**

- GitHub: https://github.com/akashkashyap000
- LinkedIn: https://www.linkedin.com/in/akash-kashyap-1357a3321/

---

⭐ If you find this project interesting, feel free to explore the repository.
