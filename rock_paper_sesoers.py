import tkinter as tk
import random

# Create the main window
root = tk.Tk()
root.title("Rock Paper Scissors") # Changed title from "Length Converter App" as per user request for Rock Paper Scissors
root.geometry("400x400")
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        return "You win!"
    else:
        return "Computer wins!"
def play_game(user_choice):
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)

    user_choice_label.config(text=f"Your choice: {user_choice.capitalize()}")
    computer_choice_label.config(text=f"Computer's choice: {computer_choice.capitalize()}")

    result = determine_winner(user_choice, computer_choice)
    result_label.config(text=f"Result: {result}")
    # Labels for displaying choices and result
user_choice_label = tk.Label(root, text="Your choice: ")
user_choice_label.pack(pady=10)

computer_choice_label = tk.Label(root, text="Computer's choice: ")
computer_choice_label.pack(pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.pack(pady=10)

# Buttons for user's choice
rock_button = tk.Button(root, text="Rock", command=lambda: play_game("rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(root, text="Paper", command=lambda: play_game("paper"))
paper_button.pack(pady=5)

scissors_button = tk.Button(root, text="Scissors", command=lambda: play_game("scissors"))
scissors_button.pack(pady=5)
# Run the Tkinter event loop
root.mainloop()
import tkinter as tk
import random

# Create the main window
root = tk.Tk()
root.title("Rock Paper Scissors") # Changed title from "Length Converter App" as per user request for Rock Paper Scissors
root.geometry("400x400")

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def play_game(user_choice):
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)

    user_choice_label.config(text=f"Your choice: {user_choice.capitalize()}")
    computer_choice_label.config(text=f"Computer's choice: {computer_choice.capitalize()}")

    result = determine_winner(user_choice, computer_choice)
    result_label.config(text=f"Result: {result}")

# Labels for displaying choices and result
user_choice_label = tk.Label(root, text="Your choice: ")
user_choice_label.pack(pady=10)

computer_choice_label = tk.Label(root, text="Computer's choice: ")
computer_choice_label.pack(pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.pack(pady=10)

# Buttons for user's choice
rock_button = tk.Button(root, text="Rock", command=lambda: play_game("rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(root, text="Paper", command=lambda: play_game("paper"))
paper_button.pack(pady=5)

scissors_button = tk.Button(root, text="Scissors", command=lambda: play_game("scissors"))
scissors_button.pack(pady=5)

# Run the Tkinter event loop
root.mainloop()