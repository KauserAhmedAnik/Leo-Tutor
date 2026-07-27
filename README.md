# Leo-Tutor
# 🤖 Leo: Multi-Agent AI Tutor

Leo is a **Multi-Agent AI Tutor** built using **CrewAI**, **GitHub Models**, and **Streamlit**. Instead of using a single AI assistant, Leo consists of multiple specialized AI agents that collaborate to teach students, generate quizzes, evaluate answers, and provide personalized feedback.

This project was developed as part of the **Exam Week 4 Assignment** on Multi-Agent AI Systems.

---

# Features

* 🤖 Multi-Agent Architecture using CrewAI
* 🧠 Coordinator Agent for task orchestration
* 📚 Explainer Agent for teaching concepts
* ❓ Quiz Master Agent for generating quizzes
* ✅ Evaluator Agent for grading and feedback
* 💾 Student memory to remember topics and progress
* 🌐 Streamlit web interface
* 🔐 Secure API key management using `.env`
* ⚙️ GitHub Models integration
* 🔄 Sequential workflow with real agent handoffs

---

# Project Structure

```text
Leo-MultiAgent-AI-Tutor/
│
├── app.py              # Streamlit interface
├── main.py             # CLI version
├── agents.py           # CrewAI agent definitions
├── tasks.py            # Task definitions
├── crew_setup.py       # Crew orchestration
├── prompts.py          # Prompt templates
├── memory.py           # Student memory
├── requirements.txt    # Project dependencies
├── .env.example        # Environment variable template
├── .gitignore
└── README.md
```

---

# Multi-Agent Workflow

```
Student
    │
    ▼
Coordinator
    │
    ▼
Explainer
    │
    ▼
Quiz Master
    │
    ▼
Student Answers
    │
    ▼
Evaluator
    │
    ▼
Feedback & Recommendation
```

---

# Agent Roles

## 🧠 Coordinator

Responsibilities:

* Receives the student's learning request
* Plans the tutoring workflow
* Delegates tasks to other agents
* Handles unclear requests
* Coordinates the entire tutoring session

---

## 📚 Explainer

Responsibilities:

* Explains concepts step by step
* Uses simple language
* Provides examples
* Summarizes the lesson

---

## ❓ Quiz Master

Responsibilities:

* Creates practice questions
* Generates both Multiple Choice and Short Answer questions
* Produces structured quiz output

---

## ✅ Evaluator

Responsibilities:

* Evaluates student answers
* Calculates scores
* Identifies mistakes
* Provides constructive feedback
* Recommends further study topics

---

# Technologies Used

* Python 3.13+
* CrewAI
* GitHub Models
* Streamlit
* Python Dotenv
* Pydantic

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/KauserAhmedAnik/Leo-MultiAgent-AI-Tutor.git

cd Leo-MultiAgent-AI-Tutor
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

Git Bash

```bash
source venv/Scripts/activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
GITHUB_TOKEN=your_github_token

GITHUB_MODEL=openai/gpt-4.1-mini
```

---

# Running the Project

## Streamlit Interface

```bash
streamlit run app.py
```

---

## CLI Version

```bash
python main.py
```

---

# Example Usage

Student Name:

```
Anik
```

Topic:

```
Binary Search
```

Leo will:

1. Coordinate the learning session.
2. Explain Binary Search.
3. Generate a quiz.
4. Accept student answers.
5. Evaluate responses.
6. Provide personalized feedback.

---

# Memory

Leo stores:

* Student Name
* Current Topic
* Lesson History
* Quiz Scores
* Feedback History
* Average Score

This enables personalized tutoring throughout the session.

---

# Error Handling

The Coordinator Agent manages:

* Missing topics
* Invalid inputs
* Agent failures
* Unexpected exceptions

This ensures a smoother user experience.

---

# Future Improvements

* Persistent database for student history
* PDF study notes generation
* Voice-based tutoring
* Image-based question support
* Adaptive difficulty quizzes
* Dashboard with learning analytics
* Multi-language support

---

# License

This project is created for educational purposes as part of an academic assignment.

---

# Author

**Anik**

Exam Week 4 — Multi-Agent AI Tutor using CrewAI

