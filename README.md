
# AI Code Review Agent

An agentic AI application for automated,
context-aware GitHub pull request reviews.

## Overview

The project aims to integrate Claude Agent SDK,
Azure AI Foundry and GitHub MCP to automatically
review pull requests, investigate related code
and publish actionable inline review comments.

## Technology Stack

- Python
- FastAPI
- Claude Agent SDK
- Claude on Azure AI Foundry
- GitHub MCP Server
- GitHub REST API
- Pydantic
- Pytest
- Docker
- GitHub Actions

## Planned Features

- Automated GitHub pull request reviews
- Autonomous repository exploration
- Read-only agent tool permissions
- Context-aware code analysis
- Structured review findings
- Inline pull request comments
- Token usage and estimated cost tracking
- AI evaluation suite with seeded defects

## Getting Started

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Configure environment variables:

```powershell
Copy-Item .env.example .env
```

Run the application:

```powershell
python -m uvicorn app.main:app --reload
```

API Documentation:
http://127.0.0.1:8000/docs

Run automated tests:

```powershell
python -m pytest -v
```


