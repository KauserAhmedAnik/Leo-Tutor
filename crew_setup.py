from crewai import Crew, Process
from agents import (
    coordinator,
    explainer,
    quiz_master,
    evaluator
)

from tasks import (
    create_coordinator_task,
    create_explainer_task,
    create_quiz_task,
    create_evaluation_task
)

class LeoTutorCrew:
    """
    Creates and manages Leo's CrewAI tutoring workflow.
    """

    def __init__(self):
        pass

    def teach(
        self,
        topic,
        student_answers=""
    ):
        """
        Executes the complete tutoring workflow.

        Returns:
            Dictionary containing all agent outputs.
        """

        # -----------------------------
        # Step 1: Coordinator
        # -----------------------------
        print("\n========== Coordinator ==========\n")

        coordinator_task = create_coordinator_task(topic)

        coordinator_crew = Crew(
            agents=[coordinator],
            tasks=[coordinator_task],
            process=Process.sequential,
            verbose=True
        )

        coordinator_result = coordinator_crew.kickoff(inputs={})

        # -----------------------------
        # Step 2: Explainer
        # -----------------------------
        print("\n========== Explainer ==========\n")

        explainer_task = create_explainer_task(topic)

        explainer_crew = Crew(
            agents=[explainer],
            tasks=[explainer_task],
            process=Process.sequential,
            verbose=True
        )

        explanation = explainer_crew.kickoff(inputs={})

        # -----------------------------
        # Step 3: Quiz Master
        # -----------------------------
        print("\n========== Quiz Master ==========\n")

        quiz_task = create_quiz_task(topic)

        quiz_crew = Crew(
            agents=[quiz_master],
            tasks=[quiz_task],
            process=Process.sequential,
            verbose=True
        )

        quiz = quiz_crew.kickoff(inputs={})

        # -----------------------------
        # Step 4: Evaluator
        # -----------------------------
        evaluation = None

        if student_answers.strip():

            print("\n========== Evaluator ==========\n")

            evaluation_task = create_evaluation_task(
                quiz=quiz,
                student_answers=student_answers
            )

            evaluator_crew = Crew(
                agents=[evaluator],
                tasks=[evaluation_task],
                process=Process.sequential,
                verbose=True
            )

            evaluation = evaluator_crew.kickoff(inputs={})

        # -----------------------------
        # Return everything
        # -----------------------------

        return {
            "coordinator": coordinator_result,
            "lesson": explanation,
            "quiz": quiz,
            "evaluation": evaluation
        }
    def evaluate(self, quiz, student_answers):

     evaluation_task = create_evaluation_task(
        quiz=quiz,
        student_answers=student_answers
    )

     evaluator_crew = Crew(
        agents=[evaluator],
        tasks=[evaluation_task],
        process=Process.sequential,
        verbose=True
    )

     evaluation = evaluator_crew.kickoff(inputs={})

     return evaluation