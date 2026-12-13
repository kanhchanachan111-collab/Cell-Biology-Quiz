# Medical Study Quiz App

A simple interactive Cell Biology multiple-choice quiz built with Python and Streamlit.

## Features
- 10 Cell Biology multiple-choice questions
- Answer selection and submission
- Checks that all questions are answered
- Automatic score and percentage calculation
- Correct-answer review with short explanations
- Restart button

## Requirements
- Python 3.9 or newer
- Internet connection for the initial Streamlit installation

## Run the application

1. Extract this ZIP folder.
2. Open the extracted `medical_quiz_app` folder in VS Code.
3. Open the VS Code terminal.
4. Install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the website:

   ```bash
   python -m streamlit run app.py
   ```

6. Streamlit will open the quiz in your browser. If it does not, copy the local URL shown in the terminal (usually `http://localhost:8501`) into your browser.

## Project structure

- `app.py` — Python code for the quiz interface, question data, answer checking, scoring, and results.
- `requirements.txt` — Python package required to run the application.
- `README.md` — Setup and usage instructions.

## How the Python backend works

The question list stores each question, its choices, correct answer, and explanation. When the user submits the form, Python compares each selected answer with the correct answer, calculates the score, and displays the results. Streamlit's session state keeps the submitted answers available while the results page is displayed.

## AI-assisted development note

This project was developed with assistance from ChatGPT for planning, generating, and explaining Python code. The application uses Python and Streamlit; it does not require an LLM API or an AI model to answer quiz questions.
