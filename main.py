import sys

from dotenv import load_dotenv
from memory import StudentMemory
from crew_setup import LeoTutorCrew
# from memory import StudentMemory # Removed import
# from crew_setup import LeoTutorCrew # Removed import

load_dotenv()


def print_header():
    print("=" * 60)
    print("        Leo - Multi-Agent AI Tutor")
    print("=" * 60)


def main():

    print_header()

    memory = StudentMemory()

    # -----------------------------
    # Student Information
    # -----------------------------

    student_name = input("\nEnter your name: ").strip()

    while not student_name:
        print("Name cannot be empty.")
        student_name = input("Enter your name: ").strip()

    memory.set_student(student_name)

    # -----------------------------
    # Topic
    # -----------------------------

    topic = input("\nWhat topic do you want to study?\n> ").strip()

    while not topic:
        print("Please enter a valid topic.")
        topic = input("> ").strip()

    memory.set_topic(topic)
    memory.add_lesson(topic)

    print("\n")
    print("=" * 60)
    print("Coordinator is organizing your lesson...")
    print("=" * 60)

    tutor = LeoTutorCrew()

    try:

        result = tutor.teach(topic=topic)

    except Exception as e:

        print("\nAn error occurred while running Leo.")
        print(e)
        return

    # -----------------------------
    # Lesson
    # -----------------------------

    print("\n")
    print("=" * 60)
    print("LESSON")
    print("=" * 60)

    print(result["lesson"])

    # -----------------------------
    # Quiz
    # -----------------------------

    print("\n")
    print("=" * 60)
    print("QUIZ")
    print("=" * 60)

    print(result["quiz"])

    print("\n")

    print("Answer the questions below.")

    student_answers = input(
        "\nPaste your answers exactly as requested by the quiz:\n\n"
    )

    print("\n")
    print("=" * 60)
    print("Evaluator is checking your answers...")
    print("=" * 60)

    try:

        evaluation_result = tutor.teach(
            topic,
            student_answers
        )

    except Exception as e:

        print(e)
        return

    print("\n")
    print("=" * 60)
    print("FEEDBACK")
    print("=" * 60)

    print(evaluation_result["evaluation"])

    # -----------------------------
    # Memory Update
    # -----------------------------

    score = input(
        "\nEnter the score shown by the evaluator (example: 4): "
    )

    try:
        memory.add_score(int(score))
    except:
        pass

    memory.add_feedback(str(evaluation_result["evaluation"]))

    # -----------------------------
    # Session Summary
    # -----------------------------

    print("\n")
    print("=" * 60)
    print("SESSION SUMMARY")
    print("=" * 60)

    summary = memory.summary()

    print(f"Student : {summary['student']}")
    print(f"Topic   : {summary['current_topic']}")
    print(f"Lessons : {summary['lessons_completed']}")
    print(f"Scores  : {summary['quiz_scores']}")
    print(f"Average : {summary['average_score']}")

    print("\nThank you for using Leo AI Tutor!")


if __name__ == "__main__":
    main()