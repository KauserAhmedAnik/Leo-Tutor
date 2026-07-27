class StudentMemory:
    """
    Stores information about the current student during the session.
    """

    def __init__(self):
        self.student_name = ""
        self.current_topic = ""
        self.lesson_history = []
        self.quiz_scores = []
        self.feedback_history = []

    # -----------------------------
    # Student Information
    # -----------------------------

    def set_student(self, name):
        self.student_name = name

    def get_student(self):
        return self.student_name

    # -----------------------------
    # Current Topic
    # -----------------------------

    def set_topic(self, topic):
        self.current_topic = topic

    def get_topic(self):
        return self.current_topic

    # -----------------------------
    # Lesson History
    # -----------------------------

    def add_lesson(self, topic):
        self.lesson_history.append(topic)

    def get_lessons(self):
        return self.lesson_history

    # -----------------------------
    # Quiz Scores
    # -----------------------------

    def add_score(self, score):
        self.quiz_scores.append(score)

    def get_scores(self):
        return self.quiz_scores

    def average_score(self):
        if len(self.quiz_scores) == 0:
            return 0

        return round(sum(self.quiz_scores) / len(self.quiz_scores), 2)

    # -----------------------------
    # Feedback
    # -----------------------------

    def add_feedback(self, feedback):
        self.feedback_history.append(feedback)

    def get_feedback(self):
        return self.feedback_history

    # -----------------------------
    # Summary
    # -----------------------------

    def summary(self):
        return {
            "student": self.student_name,
            "current_topic": self.current_topic,
            "lessons_completed": self.lesson_history,
            "quiz_scores": self.quiz_scores,
            "average_score": self.average_score(),
            "feedback": self.feedback_history
        }