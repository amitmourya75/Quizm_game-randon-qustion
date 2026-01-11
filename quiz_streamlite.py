import streamlit as st
import random

# ----------------- Question Class -----------------
class Question:
    def __init__(self, chapter, question, options, answer):
        self.chapter = chapter
        self.question = question
        self.options = options
        self.answer = answer

    def check(self, user_answer):
        return user_answer.upper() == self.answer.upper()


# ----------------- Quiz Class -----------------
class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0

    def load_questions(self, filename):
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) < 7:
                    continue
                chapter = parts[0].strip("[]")
                question = parts[1]
                options = parts[2:6]
                answer = parts[6]
                self.questions.append(Question(chapter, question, options, answer))

    def get_random_questions(self, chapter=None, num_questions=10):
        if chapter:
            filtered = [q for q in self.questions if q.chapter.lower() == chapter.lower()]
        else:
            filtered = self.questions
        if not filtered:
            return []
        num_questions = min(num_questions, len(filtered))
        return random.sample(filtered, num_questions)


# ----------------- Streamlit App -----------------
st.set_page_config(page_title="Python Quiz Game", layout="centered")
st.title("🎯 Python Quiz Game")

quiz = Quiz()
quiz.load_questions("qustions.txt")  # aapka questions file

# ----------------- Sidebar -----------------
st.sidebar.header("Quiz Settings")
chapters = ["All"] + sorted(set(q.chapter for q in quiz.questions))
selected_chapter = st.sidebar.selectbox("Select Chapter", chapters)
num_questions = st.sidebar.slider("Number of Questions", 1, 20, 10)

start_quiz = st.sidebar.button("Start Quiz")

# ----------------- Initialize session state -----------------
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'score' not in st.session_state:
    st.session_state.score = 0

# ----------------- Start Quiz -----------------
if start_quiz:
    if selected_chapter == "All":
        st.session_state.questions = quiz.get_random_questions(num_questions=num_questions)
    else:
        st.session_state.questions = quiz.get_random_questions(chapter=selected_chapter, num_questions=num_questions)
    
    st.session_state.current_question = 0
    st.session_state.score = 0

# ----------------- Show Questions -----------------
if st.session_state.questions and st.session_state.current_question < len(st.session_state.questions):
    q_idx = st.session_state.current_question
    q = st.session_state.questions[q_idx]

    st.subheader(f"Question {q_idx+1} of {len(st.session_state.questions)}")
    st.markdown(f"**Chapter:** {q.chapter}")
    st.markdown(f"**{q.question}**")

    user_choice = st.radio("Choose an answer:", q.options, key=q_idx)

    if st.button("Submit Answer", key=f"submit{q_idx}"):
        if q.check(user_choice[0]):  # check first letter (A/B/C/D)
            st.success("✔️ Correct Answer!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Wrong Answer! Correct answer: {q.answer}")

        st.session_state.current_question += 1
        st.experimental_rerun = lambda: None  # <-- remove experimental_rerun
        st._rerun() if hasattr(st, "_rerun") else None  # Streamlit 1.25+ auto rerun

# ----------------- Show Result -----------------
elif st.session_state.questions and st.session_state.current_question >= len(st.session_state.questions):
    st.subheader("🎉 Quiz Completed!")
    total_questions = len(st.session_state.questions)
    st.markdown(f"**Score:** {st.session_state.score} / {total_questions}")
    percentage = (st.session_state.score / total_questions) * 100
    st.markdown(f"**Percentage:** {percentage:.2f}%")
    if percentage >= 50:
        st.success("Result: PASS ✔️")
    else:
        st.error("Result: FAIL ❌")

    if st.button("Restart Quiz"):
        st.session_state.questions = []
        st.session_state.current_question = 0
        st.session_state.score = 0
