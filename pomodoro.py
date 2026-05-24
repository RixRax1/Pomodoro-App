from tkinter import *
from tkinter import messagebox
import math
import sys
from pathlib import Path

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Trebuchet MS"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 0
timer = None

# Finn filer riktig både i .py og pakket app
BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
TOMATO_PATH = BASE_DIR / "tomato.png"


def make_button(text, command, bg, active_bg):
    button = Label(
        text=text,
        bg=bg,
        fg="white",
        font=(FONT_NAME, 12, "bold"),
        padx=25,
        pady=10,
        width=8,
        cursor="hand2"
    )
    button.normal_bg = bg
    button.bind("<Button-1>", lambda event: command())
    button.bind("<Enter>", lambda event: button.config(bg=active_bg))
    button.bind("<Leave>", lambda event: button.config(bg=button.normal_bg))
    return button

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global reps, timer
    if timer is not None:
        window.after_cancel(timer)
        timer = None

    reps = 0
    title_label.config(text="Timer", fg=GREEN)
    canvas.itemconfig(timer_text, text="00:00")
    check_marks.config(text="")
    start_button.normal_bg = "#4CAF50"
    start_button.config(text="Start", bg="#4CAF50")

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    if timer is not None:
        return

    start_button.normal_bg = "#3e8e41"
    start_button.config(text="Running...", bg="#3e8e41")
    reps += 1

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        title_label.config(text="Break", fg=RED)
        count_down(long_break_sec)
    elif reps % 2 == 0:
        title_label.config(text="Break", fg=PINK)
        count_down(short_break_sec)
    else:
        title_label.config(text="Work", fg=GREEN)
        count_down(work_sec)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global timer

    count_min = math.floor(count / 60)
    count_sec = count % 60

    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        next_rep = reps + 1
        timer = None

        if next_rep % 8 == 0:
            messagebox.showinfo("Pomodoro", "Time for a long break! 🧘")
        elif next_rep % 2 == 0:
            messagebox.showinfo("Pomodoro", "Time for a short break! ☕")
        else:
            messagebox.showinfo("Pomodoro", "Break is over - back to work! 💪")

        start_timer()

        marks = ""
        work_sessions = math.floor(reps / 2)
        for _ in range(work_sessions):
            marks += "✓"
        check_marks.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)

title_label = Label(
    text="Timer",
    fg=GREEN,
    bg=YELLOW,
    font=(FONT_NAME, 32, "bold")
)
title_label.grid(column=1, row=0)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
canvas.grid(row=1, column=1)

tomato_img = PhotoImage(file=str(TOMATO_PATH))
window.iconphoto(True, tomato_img)

canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(
    100,
    130,
    text="00:00",
    fill="white",
    font=(FONT_NAME, 25, "bold")
)

start_button = make_button(
    text="Start",
    command=start_timer,
    bg="#4CAF50",
    active_bg="#45a049"
)
start_button.grid(column=0, row=2, padx=10, pady=20)

reset_button = make_button(
    text="Reset",
    command=reset_timer,
    bg="#f44336",
    active_bg="#da190b"
)
reset_button.grid(column=2, row=2, padx=10, pady=20)

check_marks = Label(
    text="",
    fg=GREEN,
    bg=YELLOW,
    font=(FONT_NAME, 18, "bold")
)
check_marks.grid(column=1, row=3, pady=10)

window.mainloop()
