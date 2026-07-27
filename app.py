import streamlit as st
from dotenv import load_dotenv

from crew_setup import LeoTutorCrew
from memory import StudentMemory

load_dotenv()

# ----------------------------
# Page Configuration
# ----------------------------

st.set_page_config(
    page_title="Leo Multi-Agent AI Tutor",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------
# Session State
# ----------------------------

if "memory" not in st.session_state:
    st.session_state.memory = StudentMemory()

if "quiz" not in st.session_state:
    st.session_state.quiz = ""

if "topic" not in st.session_state:
    st.session_state.topic = ""

# ----------------------------
# Title
# ----------------------------

st.title("🤖 Leo - Multi-Agent AI Tutor")

st.write(
    """
Welcome to **Leo**, your AI tutor.

Four AI agents collaborate to teach you.

- 🧠 Coordinator
- 📚 Explainer
- ❓ Quiz Master
- ✅ Evaluator
"""
)

st.divider()

# ----------------------------
# Sidebar
# ----------------------------

st.sidebar.header("Student Information")

student = st.sidebar.text_input("Student Name")

topic = st.sidebar.text_input("Study Topic")

start = st.sidebar.button("Start Learning")

# ----------------------------
# Start Learning
# ----------------------------

if start:

    if student == "" or topic == "":
        st.error("Please enter both student name and topic.")

    else:

        st.session_state.memory.set_student(student)
        st.session_state.memory.set_topic(topic)
        st.session_state.memory.add_lesson(topic)

        tutor = LeoTutorCrew()

        # ----------------------------
        # Coordinator
        # ----------------------------

        with st.status("🧠 Coordinator is planning...", expanded=True) as status:

            result = tutor.teach(topic)

            status.update(
                label="Coordinator Finished",
                state="complete"
            )

        st.success("Coordinator completed.")

        st.subheader("🧠 Coordinator")

        st.write(result["coordinator"])

        # ----------------------------
        # Explainer
        # ----------------------------

        st.subheader("📚 Explainer")

        st.write(result["lesson"])

        # ----------------------------
        # Quiz
        # ----------------------------

        st.subheader("❓ Quiz Master")

        st.code(result["quiz"], language="json")

        st.session_state.quiz = result["quiz"]
        st.session_state.topic = topic

st.divider()

# ----------------------------
# Evaluation
# ----------------------------

if st.session_state.quiz != "":

    st.header("Answer the Quiz")

    answers = st.text_area(
        "Enter your answers",
        height=200
    )

    evaluate = st.button("Submit Answers")

    if evaluate:

        tutor = LeoTutorCrew()

        with st.status("✅ Evaluator is grading...", expanded=True) as status:

            evaluation = tutor.evaluate(
                quiz=st.session_state.quiz,
                student_answers=answers

            )

            status.update(
                label="Evaluation Complete",
                state="complete"
            )

        st.subheader("Evaluation")

        st.write(evaluation)

        score = st.number_input(
            "Enter score (if shown)",
            min_value=0,
            max_value=5,
            step=1
        )

        if st.button("Save Score"):

            st.session_state.memory.add_score(score)
            st.session_state.memory.add_feedback(
                str(evaluation)
            )

            st.success("Saved!")

st.divider()

# ----------------------------
# Memory
# ----------------------------

st.header("📈 Student Progress")

summary = st.session_state.memory.summary()

st.write("**Student:**", summary["student"])
st.write("**Current Topic:**", summary["current_topic"])
st.write("**Lessons:**", summary["lessons_completed"])
st.write("**Scores:**", summary["quiz_scores"])
st.write("**Average Score:**", summary["average_score"])