import tkinter as tk
import random

jokes = [
    "Why did the chicken cross the road?To get to the other side.",
    "What happens if you boil a clown?You get a laughing stock.",
    "Why don't programmers like nature?It has too many bugs.",
    "What do you call fake spaghetti?An impasta.",
    "Why did the scarecrow win an award?Because he was outstanding in his field.",
    "Why did the math book look sad?It had too many problems."
]

def new_joke():
    global setup, punchline
    joke = random.choice(jokes)
    setup, punchline = joke.split("?", 1)
    lbl_setup.config(text=setup + "?")
    lbl_punchline.config(text="")
    btn_reveal.config(state="normal")

def reveal_punchline():
    lbl_punchline.config(text=punchline.strip())
    btn_reveal.config(state="disabled")

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("Alexa Joke Teller")
root.geometry("600x400")
root.configure(bg="#20232a")

lbl_title = tk.Label(root, text="Alexa, tell me a joke!", font=("Arial", 18, "bold"), fg="#61dafb", bg="#20232a")
lbl_title.pack(pady=20)

lbl_setup = tk.Label(root, text="Click below to hear a joke!", font=("Arial", 14), wraplength=500, fg="white", bg="#20232a")
lbl_setup.pack(pady=30)

lbl_punchline = tk.Label(root, text="", font=("Arial", 14, "italic"), fg="#ffd700", wraplength=500, bg="#20232a")
lbl_punchline.pack(paddy=10)

frame_buttons = tk.Frame(root, bg="#20232a")
frame_buttons.pack(pady=20)

btn_new = tk.Button(frame_buttons, text="🎤 Tell Me a Joke", font=("Arial", 12), bg="#61dafb", fg="black", width=18, command=new_joke)
btn_new.grid(row=0, column=0, paddy=10)

btn_reveal = tk.Button(frame_buttons, text="Reveal Punchline", font=("Arial", 12), bg="#ffd700", fg="black", width=18, command=reveal_punchline, state="disabled")
btn_reveal.grid(row=0, column=1, pady=10)

btn_exit = tk.Button(root, text="Exit", font=("Arial", 12), bg="#ff4d4d", fg="white", width=15, command=exit_app)
btn_exit.pack(paddy=20)

root.mainloop()