import tkinter as tk
from tkinter import messagebox, simpledialog
import time
import os
import random
from datetime import datetime
import threading

FILE_NAME = "study_log.txt"

quotes = [
    "Push yourself, because no one else will do it for you.",
    "Small progress is still progress.",
    "Stay focused and never give up.",
    "Success starts with self-discipline.",
    "Dream big. Work hard."
]

# ---------- TIMER FUNCTION ----------
def run_timer(seconds):
    while seconds >= 0:
        mins = seconds // 60
        secs = seconds % 60
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        time.sleep(1)
        seconds -= 1

    messagebox.showinfo("Done", "Time's up!")
    timer_label.config(text="00:00")

# ---------- STUDY SESSION ----------
def start_session():
    minutes = simpledialog.askinteger("Input", "Enter study time (minutes):")
    if not minutes:
        return

    seconds = minutes * 60
    threading.Thread(target=run_timer, args=(seconds,), daemon=True).start()

    subject = simpledialog.askstring("Input", "What did you study?")
    save_session(subject, minutes)

    messagebox.showinfo("Motivation", random.choice(quotes))

# ---------- SAVE SESSION ----------
def save_session(subject, minutes):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILE_NAME, "a") as file:
        file.write(f"{now} | {subject} - {minutes} minutes\n")

# ---------- TOTAL TIME ----------
def show_total_time():
    if not os.path.exists(FILE_NAME):
        messagebox.showinfo("Info", "No study data yet.")
        return

    total = 0
    with open(FILE_NAME, "r") as file:
        for line in file:
            try:
                mins = int(line.split("-")[1].split()[0])
                total += mins
            except:
                pass

    messagebox.showinfo("Total Study Time", f"{total} minutes")

# ---------- LAST 5 SESSIONS ----------
def show_last_sessions():
    if not os.path.exists(FILE_NAME):
        messagebox.showinfo("Info", "No study data yet.")
        return

    with open(FILE_NAME, "r") as file:
        lines = file.readlines()[-5:]

    text = "".join(lines) if lines else "No sessions found."
    messagebox.showinfo("Last 5 Sessions", text)

# ---------- POMODORO ----------
def pomodoro():
    def run():
        run_timer(25 * 60)
        subject = simpledialog.askstring("Input", "What did you study?")
        save_session(subject, 25)

        messagebox.showinfo("Break", "Take a 5 minute break!")
        run_timer(5 * 60)

        messagebox.showinfo("Motivation", random.choice(quotes))

    threading.Thread(target=run, daemon=True).start()

# ---------- GUI WINDOW ----------
root = tk.Tk()
root.title("Smart Study Tracker")
root.geometry("350x400")

title = tk.Label(root, text="📚 Study Tracker", font=("Arial", 16))
title.pack(pady=10)

timer_label = tk.Label(root, text="00:00", font=("Arial", 24))
timer_label.pack(pady=10)

btn1 = tk.Button(root, text="Start Study Session", width=25, command=start_session)
btn1.pack(pady=5)

btn2 = tk.Button(root, text="Pomodoro Mode", width=25, command=pomodoro)
btn2.pack(pady=5)

btn3 = tk.Button(root, text="Show Total Time", width=25, command=show_total_time)
btn3.pack(pady=5)

btn4 = tk.Button(root, text="Show Last 5 Sessions", width=25, command=show_last_sessions)
btn4.pack(pady=5)

btn5 = tk.Button(root, text="Exit", width=25, command=root.quit)
btn5.pack(pady=20)

root.mainloop()