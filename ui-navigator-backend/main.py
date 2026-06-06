import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load secrets from repo-root .env.local (local dev only)
load_dotenv(Path(__file__).resolve().parent.parent / ".env.local")
from pydantic import BaseModel, Field

from ui_navigator_agent import run_agent_task

# Create the FastAPI application
app = FastAPI(title="UI Navigator Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


# Request body for POST /run
class RunTaskRequest(BaseModel):
    website_url: str = Field(..., example="https://example.com")
    goal: str = Field(..., example="Click the login button")
    task_name: str = Field(..., example="login_test")


@app.get("/")
def home():
    """Simple health check."""
    return {"status": "ok", "message": "UI Navigator backend is running"}


def _execute_agent(website_url: str, goal: str, task_name: str) -> dict:
    if not os.environ.get("OPENAI_API_KEY"):
        return {
            "status": "error",
            "error": "OPENAI_API_KEY is not set",
        }

    return run_agent_task(
        website_url=website_url,
        goal=goal,
        task_name=task_name,
        interactive=False,
    )


@app.get("/run")
def run_task_get(website_url: str, goal: str, task_name: str):
    """Run the agent via GET query params (used by the Vercel frontend)."""
    return _execute_agent(website_url, goal, task_name)


@app.post("/run")
def run_task_post(request: RunTaskRequest):
    """Run the agent via JSON body."""
    return _execute_agent(request.website_url, request.goal, request.task_name)
