import tkinter as tk
import random

# Generate random number
number = random.randint(1, 100)
attempts = 0


def check_guess():
    global attempts
    guess = entry.get()

    if not guess.isdigit():
        result_label.config(text="Enter a valid number!")
        return

    guess = int(guess)
    attempts += 1

    if guess < number:
        result_label.config(text="Too low! Try again.")
    elif guess > number:
        result_label.config(text="Too high! Try again.")
    else:
        result_label.config(
            text=f"🎉 Correct! You guessed it in {attempts} tries!"
        )


def restart_game():
    global number, attempts
    number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="Game restarted! Guess the new number.")
    entry.delete(0, tk.END)


# Window
window = tk.Tk()
window.title("Guess The Number")
window.geometry("350x200")
window.resizable(False, False)

title = tk.Label(window, text="Guess a number (1-100)", font=("Arial", 16))
title.pack(pady=10)

entry = tk.Entry(window, font=("Arial", 14))
entry.pack()

guess_button = tk.Button(window, text="Guess", command=check_guess)
guess_button.pack(pady=5)

restart_button = tk.Button(window, text="Restart", command=restart_game)
restart_button.pack()

result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

window.mainloop()
