import tkinter as tk
import random

def randomInt(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

def decideOperation():
    return random.choice(["+", "-"])

def grade_from_score(score):
    if score >= 90: return "A+"
    elif score >= 80: return "A"
    elif score >= 70: return "B"
    elif score >= 60: return "C"
    elif score >= 50: return "D"
    else: return "F"

class ArithmeticQuiz:
    def __init__(self):
        self.level = None
        self.score = 0
        self.question_number = 0
        self.num1 = 0
        self.num2 = 0
        self.op = ""
        self.correct_ans = 0
        self.attempt = 1

quiz = ArithmeticQuiz()

def start_quiz(selected_level):
    quiz.level = selected_level
    quiz.score = 0
    quiz.question_number = 0
    show_next_question()
    frame_menu.pack_forget()
    frame_quiz.pack(paddy=30)

def show_next_question():
    if quiz.question_number == 10:
        end_quiz()
        return
    quiz.num1 = randomInt(quiz.level)
    quiz.num2 = randomInt(quiz.level)
    quiz.op = decideOperation()
    quiz.correct_ans = quiz.num1 + quiz.num2 if quiz.op == "+" else quiz.num1 - quiz.num2
    quiz.attempt = 1
    quiz.question_number += 1
    lbl_question.config(text=f"Question {quiz.question_number}/10:  {quiz.num1} {quiz.op} {quiz.num2} = ?")
    entry_answer.delete(0, tk.END)
    lbl_feedback.config(text="")

def check_answer():
    try:
        user_ans = int(entry_answer.get())
    except ValueError:
        lbl_feedback.config(text="Please enter a valid number.", fg="orange")
        return
    if user_ans == quiz.correct_ans:
        points = 10 if quiz.attempt == 1 else 5
        quiz.score += points
        lbl_feedback.config(text=f"Correct! +{points} points!", fg="green")
        root.after(1000, show_next_question)
    else:
        if quiz.attempt == 1:
            quiz.attempt += 1
            lbl_feedback.config(text="Incorrect. Try once more!", fg="red")
            entry_answer.delete(0, tk.END)
        else:
            lbl_feedback.config(text=f"Incorrect again! The answer was {quiz.correct_ans}.", fg="red")
            root.after(1500, show_next_question)

def end_quiz():
    frame_quiz.pack_forget()
    grade = grade_from_score(quiz.score)
    lbl_results.config(text=f"Your total score: {quiz.score}/100\nGrade: {grade}")
    frame_results.pack(pady=50)

def restart_quiz():
    frame_results.pack_forget()
    frame_menu.pack(pady=50)

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("Arithmetic Quiz Game")
root.geometry("600x400")
root.configure(bg="#1e1e1e")

frame_menu = tk.Frame(root, bg="#1e1e1e")
tk.Label(frame_menu, text="ARITHMETIC QUIZ MENU", font=("Arial", 18, "bold"), fg="#61dafb", bg="#1e1e1e").pack(pady=20)
tk.Label(frame_menu, text="Select Difficulty Level", font=("Arial", 14), fg="white", bg="#1e1e1e").pack(pady=10)
tk.Button(frame_menu, text="Easy (1-digit)", width=20, font=("Arial", 12), command=lambda: start_quiz(1), bg="#61dafb").pack(pady=5)
tk.Button(frame_menu, text="Moderate (2-digit)", width=20, font=("Arial", 12), command=lambda: start_quiz(2), bg="#ffd700").pack(pady=5)
tk.Button(frame_menu, text="Advanced (4-digit)", width=20, font=("Arial", 12), command=lambda: start_quiz(3), bg="#ff4d4d", fg="white").pack(pady=5)
frame_menu.pack(pady=50)

frame_quiz = tk.Frame(root, bg="#1e1e1e")
lbl_question = tk.Label(frame_quiz, text="", font=("Arial", 16, "bold"), fg="white", bg="#1e1e1e")
lbl_question.pack(pady=20)
entry_answer = tk.Entry(frame_quiz, font=("Arial", 14), width=10, justify="center")
entry_answer.pack(pady=10)
tk.Button(frame_quiz, text="Submit Answer", font=("Arial", 12), bg="#61dafb", width=15, command=check_answer).pack(pady=10)
lbl_feedback = tk.Label(frame_quiz, text="", font=("Arial", 12), bg="#1e1e1e")
lbl_feedback.pack(pady=10)

frame_results = tk.Frame(root, bg="#1e1e1e")
lbl_results = tk.Label(frame_results, text="", font=("Arial", 16), fg="white", bg="#1e1e1e")
lbl_results.pack(pady=20)
tk.Button(frame_results, text="Play Again", font=("Arial", 12), bg="#61dafb", width=15, command=restart_quiz).pack(pady=5)
tk.Button(frame_results, text="Exit", font=("Arial", 12), bg="#ff4d4d", fg="white", width=15, command=exit_app).pack(pady=5)

root.mainloop()
