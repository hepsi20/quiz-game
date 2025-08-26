import json
import webbrowser
import os

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
        "answer": "C"
    },
    {
        "question": "Which programming language is known as the father of all languages?",
        "options": ["A. Python", "B. C", "C. Java", "D. Assembly"],
        "answer": "B"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. James Gosling", "B. Bjarne Stroustrup", "C. Guido van Rossum", "D. Dennis Ritchie"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
        "answer": "B"
    }
]

# ✅ Write questions into a JS file
with open("questions.js", "w", encoding="utf-8") as f:
    f.write("const questions = " + json.dumps(questions, indent=2) + ";")

print("✅ questions.js generated successfully!")

# ✅ Automatically open quiz.html in default browser
html_file = os.path.abspath("quiz.html")
if os.path.exists(html_file):
    webbrowser.open(f"file://{html_file}")
    print("🌍 Opening quiz.html in your browser...")
else:
    print("⚠️ quiz.html not found! Please make sure it exists in the same folder.")
