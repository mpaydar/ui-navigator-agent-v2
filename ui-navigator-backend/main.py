import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI

# Load secrets from repo-root .env.local (local dev only)
load_dotenv(Path(__file__).resolve().parent.parent / ".env.local")
from pydantic import BaseModel, Field

from ui_navigator_agent import run_agent_task

# Create the FastAPI application
app = FastAPI(title="UI Navigator Backend")


# Request body for POST /run
class RunTaskRequest(BaseModel):
    website_url: str = Field(..., example="https://example.com")
    goal: str = Field(..., example="Click the login button")
    task_name: str = Field(..., example="login_test")


@app.get("/")
def home():
    """Simple health check."""
    return {"status": "ok", "message": "UI Navigator backend is running"}


@app.post("/run")
def run_task(request: RunTaskRequest):
    """
    Run the agent on a website.

    Set OPENAI_API_KEY in your environment before calling this endpoint.
    """
    if not os.environ.get("OPENAI_API_KEY"):
        return {
            "status": "error",
            "error": "OPENAI_API_KEY is not set",
        }

    result = run_agent_task(
        website_url=request.website_url,
        goal=request.goal,
        task_name=request.task_name,
        interactive=False,  # API mode: no terminal prompts
    )

    return result
