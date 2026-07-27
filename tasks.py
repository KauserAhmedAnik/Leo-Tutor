from crewai import Task
from agents import (
    coordinator,
    explainer,
    quiz_master,
    evaluator
)

# --------------------------------------------------
# Coordinator Task
# --------------------------------------------------

def create_coordinator_task(topic):
    return Task(
        description=f"""
A student wants to learn the topic:

{topic}

Your responsibilities:

1. Understand the request.
2. If the topic is unclear, request clarification.
3. Plan the tutoring workflow.
4. Delegate teaching to the Explainer.
5. Ensure the Quiz Master creates a quiz.
6. Ensure the Evaluator grades the student's answers.
7. Manage the complete tutoring session.
""",

        expected_output="""
A tutoring plan explaining which agents should perform
which tasks in sequence.
""",

        agent=coordinator
    )


# --------------------------------------------------
# Explainer Task
# --------------------------------------------------

def create_explainer_task(topic):

    return Task(

        description=f"""
Teach the following topic:

{topic}

Requirements:

- Explain simply.
- Teach step by step.
- Include examples.
- Finish with a short summary.
""",

        expected_output="""
Topic

Explanation

Example

Summary
""",

        agent=explainer
    )


# --------------------------------------------------
# Quiz Task
# --------------------------------------------------

def create_quiz_task(topic):

    return Task(

        description=f"""
Create a quiz about:

{topic}

Rules:

Create exactly FIVE questions.

Include:

• 3 Multiple Choice

• 2 Short Answer

Return JSON only.
""",

        expected_output="""
{
    "questions":[
        {
            "id":1,
            "type":"mcq",
            "question":"...",
            "options":["A","B","C","D"],
            "answer":"..."
        }
    ]
}
""",

        agent=quiz_master
    )


# --------------------------------------------------
# Evaluation Task
# --------------------------------------------------

def create_evaluation_task(
    quiz,
    student_answers
):

    return Task(

        description=f"""
Evaluate the student's answers.

Quiz:

{quiz}

Student Answers:

{student_answers}

Instructions:

1. Compare every answer.

2. Calculate the score.

3. Explain mistakes.

4. Encourage the student.

5. Suggest revision topics.
""",

        expected_output="""
Score:

Correct Answers:

Mistakes:

Feedback:

Recommendation:
""",

        agent=evaluator
    )