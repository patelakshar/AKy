import tkinter as tk
from tkinter import messagebox
import random
import datetime

root = tk.Tk()
root.title("A Small Question For Shivangi ❤️")
root.geometry("600x450")
root.config(bg="#ffe6f2")

canvas = tk.Canvas(root, width=600, height=450, bg="#ffe6f2", highlightthickness=0)
canvas.pack(fill="both", expand=True)

hearts = []

def create_heart():
    x = random.randint(0, 600)
    heart = canvas.create_text(x, 450, text="💖", font=("Arial", 16))
    hearts.append(heart)

def animate_hearts():
    for heart in hearts:
        canvas.move(heart, 0, -2)
        pos = canvas.coords(heart)
        if pos[1] < 0:
            canvas.coords(heart, random.randint(0,600), 450)
    root.after(50, animate_hearts)

for i in range(15):
    create_heart()

animate_hearts()

title = tk.Label(root, text="Hello Shivangi 🌸", font=("Comic Sans MS", 20, "bold"), bg="#ffe6f2")
canvas.create_window(300, 50, window=title)

text = tk.Label(root,
text="""Analyzing most beautiful person in the world... 👀
and the person who Aky values the most hahaha

I was trying to write something cool...
But Python doesn't have a library for
how amazing your smile is 😅

I was trying to add photos as well but this company laptop 😭
And your trauma I know...
This is not coz of past few days...

So...
Would you go on a date with me next week? 💕""",
font=("Comic Sans MS", 12),
bg="#ffe6f2",
justify="center")
canvas.create_window(300, 120, window=text)

today = datetime.date.today()
next_week = [today + datetime.timedelta(days=i) for i in range(7,14)]

days = [d.strftime("%A") for d in next_week]

selected_day = tk.StringVar()
selected_day.set(days[0])

dropdown = tk.OptionMenu(root, selected_day, *days)
dropdown.config(font=("Comic Sans MS", 12))
canvas.create_window(300, 200, window=dropdown)

def yes_clicked():
    messagebox.showinfo("YAY 🥳",
    f"It's a date on {selected_day.get()} then! ❤️\nI'll plan something cute 💫")

def no_clicked():
    messagebox.showinfo("Hmm 😢", "This must be a bug...\nRetrying next week 😌")

yes_btn = tk.Button(root, text="Yes 💖", command=yes_clicked, font=("Comic Sans MS", 12), bg="#ff99cc")
canvas.create_window(250, 300, window=yes_btn)

no_btn = tk.Button(root, text="No 😢", command=no_clicked, font=("Comic Sans MS", 12), bg="#ffb3d9")
canvas.create_window(350, 300, window=no_btn)

root.mainloop()