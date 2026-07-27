from crewai import Agent, LLM
from prompts import (
    COORDINATOR_PROMPT,
    EXPLAINER_PROMPT,
    QUIZMASTER_PROMPT,
    EVALUATOR_PROMPT
)

from dotenv import load_dotenv
import os

load_dotenv()
# -----------------------------
# LLM Configuration
# -----------------------------

llm = LLM(
    api_key=os.getenv("GITHUB_TOKEN"),
    base_url="https://models.github.ai/inference",
    model=os.getenv("GITHUB_MODEL"),
    provider="openai",
    temperature=0.3
)

# -----------------------------
# Coordinator Agent
# -----------------------------

coordinator = Agent(
    role="Coordinator",
    goal=(
        "Understand the student's request, manage the learning "
        "workflow, delegate tasks to the other agents, and ensure "
        "the tutoring session is completed successfully."
    ),
    backstory=COORDINATOR_PROMPT,
    llm=llm,
    verbose=True,
    memory=True,
    allow_delegation=True
)

# -----------------------------
# Explainer Agent
# -----------------------------

explainer = Agent(
    role="Explainer",
    goal=(
        "Teach concepts clearly using simple language, examples, "
        "and step-by-step explanations."
    ),
    backstory=EXPLAINER_PROMPT,
    llm=llm,
    verbose=True,
    memory=True,
    allow_delegation=False
)

# -----------------------------
# Quiz Master Agent
# -----------------------------

quiz_master = Agent(
    role="Quiz Master",
    goal=(
        "Generate high-quality quiz questions that assess the "
        "student's understanding of the topic."
    ),
    backstory=QUIZMASTER_PROMPT,
    llm=llm,
    verbose=True,
    memory=True,
    allow_delegation=False
)

# -----------------------------
# Evaluator Agent
# -----------------------------

evaluator = Agent(
    role="Evaluator",
    goal=(
        "Evaluate the student's answers, calculate the score, "
        "provide feedback, and recommend what to study next."
    ),
    backstory=EVALUATOR_PROMPT,
    llm=llm,
    verbose=True,
    memory=True,
    allow_delegation=False
)

# -----------------------------
# Export all agents
# -----------------------------

ALL_AGENTS = {
    "coordinator": coordinator,
    "explainer": explainer,
    "quiz_master": quiz_master,
    "evaluator": evaluator
}