import streamlit as st

st.set_page_config(
    page_title="Cell Biology Quiz",
    page_icon="🧬",
    layout="centered",
)

QUESTIONS = [
    {
        "question": "Which organelle is primarily responsible for producing ATP through aerobic respiration?",
        "options": ["Golgi apparatus", "Mitochondrion", "Lysosome", "Ribosome"],
        "answer": "Mitochondrion",
        "explanation": "Mitochondria generate most of the ATP produced during aerobic cellular respiration.",
    },
    {
        "question": "During which phase of the cell cycle is DNA replicated?",
        "options": ["G1 phase", "S phase", "G2 phase", "M phase"],
        "answer": "S phase",
        "explanation": "DNA synthesis occurs during the S (synthesis) phase of interphase.",
    },
    {
        "question": "Which structure controls what enters and leaves the cell?",
        "options": ["Cell membrane", "Nucleolus", "Cytoskeleton", "Chromatin"],
        "answer": "Cell membrane",
        "explanation": "The selectively permeable cell membrane regulates movement of substances into and out of the cell.",
    },
    {
        "question": "Which organelle modifies, sorts, and packages proteins?",
        "options": ["Smooth ER", "Golgi apparatus", "Peroxisome", "Mitochondrion"],
        "answer": "Golgi apparatus",
        "explanation": "The Golgi apparatus modifies, sorts, and packages proteins and lipids for delivery.",
    },
    {
        "question": "What is the basic structural and functional unit of living organisms?",
        "options": ["Tissue", "Organ", "Cell", "Organelle"],
        "answer": "Cell",
        "explanation": "The cell is the smallest unit capable of carrying out the essential functions of life.",
    },
    {
        "question": "Which type of RNA carries genetic instructions from DNA to ribosomes?",
        "options": ["tRNA", "rRNA", "mRNA", "miRNA"],
        "answer": "mRNA",
        "explanation": "Messenger RNA (mRNA) carries the coding information used by ribosomes during protein synthesis.",
    },
    {
        "question": "What is the main function of lysosomes?",
        "options": ["Protein synthesis", "Intracellular digestion", "ATP production", "Lipid synthesis"],
        "answer": "Intracellular digestion",
        "explanation": "Lysosomes contain digestive enzymes that break down cellular waste and materials taken into the cell.",
    },
    {
        "question": "Which process produces two genetically similar daughter cells?",
        "options": ["Meiosis", "Mitosis", "Fertilization", "Transcription"],
        "answer": "Mitosis",
        "explanation": "Mitosis separates duplicated chromosomes so that two daughter cells generally receive the same genetic information.",
    },
    {
        "question": "Where does translation take place?",
        "options": ["Ribosomes", "Nucleus", "Golgi apparatus", "Lysosomes"],
        "answer": "Ribosomes",
        "explanation": "Ribosomes read mRNA and assemble amino acids into a polypeptide during translation.",
    },
    {
        "question": "Which molecule is the main energy currency of the cell?",
        "options": ["DNA", "ATP", "Glucose", "RNA"],
        "answer": "ATP",
        "explanation": "ATP stores and transfers usable energy for many cellular processes.",
    },
]

def restart_quiz():
    st.session_state.submitted = False
    st.session_state.answers = {}
    st.rerun()

if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "answers" not in st.session_state:
    st.session_state.answers = {}

st.title("🧬 Cell Biology Quiz")
st.write("Test your understanding of basic cell biology.")
st.caption("10 questions · Multiple choice · Instant results")

st.divider()

if not st.session_state.submitted:
    st.info("Choose one answer for each question, then submit your quiz.")

    with st.form("quiz_form"):
        selected_answers = {}
        for index, item in enumerate(QUESTIONS):
            st.subheader(f"Question {index + 1}")
            st.write(item["question"])
            selected_answers[index] = st.radio(
                "Select your answer:",
                item["options"],
                index=None,
                key=f"question_{index}",
                label_visibility="collapsed",
            )
            if index != len(QUESTIONS) - 1:
                st.divider()

        submitted = st.form_submit_button(
            "Submit answers",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        unanswered = [i + 1 for i, answer in selected_answers.items() if answer is None]
        if unanswered:
            st.warning(
                "Please answer every question before submitting. "
                f"Questions still unanswered: {', '.join(map(str, unanswered))}."
            )
        else:
            st.session_state.answers = selected_answers
            st.session_state.submitted = True
            st.rerun()

else:
    score = sum(
        1 for index, item in enumerate(QUESTIONS)
        if st.session_state.answers.get(index) == item["answer"]
    )
    percentage = score / len(QUESTIONS) * 100

    st.subheader("Your results")
    st.metric("Your score", f"{score} / {len(QUESTIONS)}", f"{percentage:.0f}%")
    st.progress(score / len(QUESTIONS))

    if percentage == 100:
        st.success("Excellent work! You answered every question correctly.")
    elif percentage >= 70:
        st.success("Good job! Review the explanations to strengthen your knowledge.")
    elif percentage >= 50:
        st.info("Nice effort. A little more revision will help.")
    else:
        st.warning("Keep practicing. Review the explanations below and try again.")

    st.divider()
    st.subheader("Answer review")

    for index, item in enumerate(QUESTIONS):
        user_answer = st.session_state.answers.get(index)
        correct = user_answer == item["answer"]

        st.markdown(f"**Question {index + 1}. {item['question']}**")
        if correct:
            st.success(f"Correct: {item['answer']}")
        else:
            st.error(f"Your answer: {user_answer}")
            st.write(f"**Correct answer:** {item['answer']}")
        st.caption(item["explanation"])
        if index != len(QUESTIONS) - 1:
            st.divider()

    st.button("Try again", on_click=restart_quiz, type="primary", use_container_width=True)

st.divider()
st.caption("Cell Biology Quiz · Built with Python and Streamlit")
