import tkinter as tk
from tkinter import ttk, messagebox

# ====== Student Data ======
students = [
    {"code": "8439", "name": "Jake Hobbs", "course_marks": [10, 11, 10], "exam": 43},
    {"code": "2012", "name": "Fred Smith", "course_marks": [19, 18, 17], "exam": 82},
    {"code": "3321", "name": "Jo Huckleberry", "course_marks": [11, 12, 15], "exam": 55},
    {"code": "5500", "name": "Jane Doe", "course_marks": [15, 14, 13], "exam": 61}
]

def total_coursework(s): return sum(s["course_marks"])
def overall_percentage(s): return (total_coursework(s) + s["exam"]) / 160 * 100
def grade(p): return "A" if p >= 70 else "B" if p >= 60 else "C" if p >= 50 else "D" if p >= 40 else "F"

def display_student(s):
    total = total_coursework(s)
    percent = overall_percentage(s)
    g = grade(percent)
    return (f"Student Name: {s['name']}\n"
            f"Student Number: {s['code']}\n"
            f"Coursework Total: {total}/60\nExam Mark: {s['exam']}/100\n"
            f"Overall Percentage: {percent:.2f}%\nGrade: {g}\n")

def view_all():
    text_box.delete(1.0, tk.END)
    if not students:
        text_box.insert(tk.END, "No data available.\n")
        return
    text_box.insert(tk.END, "===== ALL STUDENT RECORDS =====\n\n")
    total_percent = 0
    for s in students:
        text_box.insert(tk.END, display_student(s) + "\n")
        total_percent += overall_percentage(s)
    avg = total_percent / len(students)
    text_box.insert(tk.END, "===== CLASS SUMMARY =====\n")
    text_box.insert(tk.END, f"Total Students: {len(students)}\nAverage Percentage: {avg:.2f}%\n")

def view_individual():
    selected = combo_students.get()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a student.")
        return
    for s in students:
        if f"{s['name']} ({s['code']})" == selected:
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END, display_student(s))
            break

def show_highest():
    text_box.delete(1.0, tk.END)
    best = max(students, key=lambda s: overall_percentage(s))
    text_box.insert(tk.END, "===== HIGHEST SCORE =====\n\n")
    text_box.insert(tk.END, display_student(best))

def show_lowest():
    text_box.delete(1.0, tk.END)
    lowest = min(students, key=lambda s: overall_percentage(s))
    text_box.insert(tk.END, "===== LOWEST SCORE =====\n\n")
    text_box.insert(tk.END, display_student(lowest))

def exit_program():
    root.destroy()

root = tk.Tk()
root.title("Student Marks Management")
root.geometry("600x500")
root.resizable(False, False)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_all = tk.Button(frame_buttons, text="View All Records", width=18, command=view_all)
btn_all.grid(row=0, column=0, padx=5, pady=5)

btn_highest = tk.Button(frame_buttons, text="Show Highest Score", width=18, command=show_highest)
btn_highest.grid(row=0, column=1, padx=5, pady=5)

btn_lowest = tk.Button(frame_buttons, text="Show Lowest Score", width=18, command=show_lowest)
btn_lowest.grid(row=0, column=2, padx=5, pady=5)

frame_select = tk.Frame(root)
frame_select.pack(pady=10)
tk.Label(frame_select, text="Select Student:").pack(side=tk.LEFT, padx=5)

combo_students = ttk.Combobox(frame_select, width=30,
    values=[f"{s['name']} ({s['code']})" for s in students])
combo_students.pack(side=tk.LEFT, padx=5)

btn_individual = tk.Button(frame_select, text="View Individual", command=view_individual)
btn_individual.pack(side=tk.LEFT, padx=5)

frame_text = tk.Frame(root)
frame_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

scrollbar = tk.Scrollbar(frame_text)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_box = tk.Text(frame_text, wrap="word", yscrollcommand=scrollbar.set, height=18)
text_box.pack(fill=tk.BOTH, expand=True)
scrollbar.config(command=text_box.yview)

btn_exit = tk.Button(root, text="Exit Program", width=20, command=exit_program)
btn_exit.pack(pady=10)

root.mainloop()
