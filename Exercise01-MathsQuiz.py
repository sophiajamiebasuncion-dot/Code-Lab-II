# import tkinter module as tk to make tkinter codes shorter
import tkinter as tk
import random
from tkinter import messagebox
from pathlib import Path

# colour palette for the theme
bg = "#536442"
light_green = "#F5F7EF"
olive = "#87966A"
dark_olive = "#536442"
light_text = "#E8EEDC"
text = "#34432D"
light_purple = "#E9E3F3"
purple = "#7B66A6"
dark_purple = "#4F3F72"

# feedback messages colors
correct_green = "#C9E4A5"
wrong_red = "#FF9A8F"

# global variables to be used as follows 
difficulty = 1
score = 0
question_number = 0
attempt = 0
num1 = 0
num2 = 0
operation = "+"
correct_answer = 0



# function to show the difficulty menu
def displayMenu():
    quiz_frame.pack_forget()
    result_frame.pack_forget()
    menu_frame.pack(fill="both", expand=True)


# function to get a random number depending on the difficulty level
def randomInt(level):
    if level == 1:
        return random.randint(1, 9)         # easy = single digit
    elif level == 2:
        return random.randint(10, 99)       # moderate = double digit
    else:
        return random.randint(1000, 9999)   # advanced = 4 digit


# function to randomly choose an operation
def decideOperation():
    number = random.randint(1, 2)

    if number == 1:
        return "+"
    else:
        return "-"


# function to start the quiz after choosing a difficulty
def startQuiz(level):
    global difficulty, score, question_number

    difficulty = level
    score = 0
    question_number = 0

    feedback_label.config(text="")

    menu_frame.pack_forget()
    quiz_frame.pack(fill="both", expand=True)

    displayProblem()


# function to display a new maths question
def displayProblem():
    global num1, num2, operation, correct_answer, attempt, question_number

    question_number = question_number + 1
    attempt = 1

    # get two random numbers and an operation
    num1 = randomInt(difficulty)
    num2 = randomInt(difficulty)
    operation = decideOperation()

    # make sure the answer is not negative
    if operation == "-" and num1 < num2:
        num1, num2 = num2, num1

    # calculate the correct answer
    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    # show the question number, score and maths problem
    progress_label.config(text="Question " + str(question_number) + " of 10")
    score_label.config(text="Score: " + str(score))
    question_label.config(text=str(num1) + " " + operation + " " + str(num2) + " =")

    # clear the answer box for the new question
    answer_entry.config(state="normal")
    submit_button.config(state="normal")
    answer_entry.delete(0, "end")
    answer_entry.focus()


# function to check if the answer is correct
def isCorrect(user_answer, right_answer):
    if user_answer == right_answer:
        feedback_label.config(text="Correct!", fg=correct_green)
        return True
    else:
        feedback_label.config(text="Wrong answer!", fg=wrong_red)
        return False


# function to check the user's answer
def submitAnswer():
    global score, attempt

    # get the answer entered by the user
    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a number.")
        return

    # check if the answer is correct
    if isCorrect(user_answer, correct_answer):

        # give points depending on the attempt
        if attempt == 1:
            score = score + 10
        else:
            score = score + 5

        # disable the buttons while moving to the next question
        answer_entry.config(state="disabled")
        submit_button.config(state="disabled")

        quizwin.after(800, nextQuestion)

    else:

        # give the user one more chance
        if attempt == 1:
            attempt = 2
            feedback_label.config(text="Wrong answer! Try one more time.", fg=wrong_red)

            answer_entry.delete(0, "end")
            answer_entry.focus()

        # show the correct answer if the second attempt is wrong
        else:
            feedback_label.config(text="Wrong again. The answer was " + str(correct_answer), fg=wrong_red)

            answer_entry.config(state="disabled")
            submit_button.config(state="disabled")

            quizwin.after(1200, nextQuestion)


# function to show the next question or the results
def nextQuestion():
    if question_number < 10:
        displayProblem()
    else:
        displayResults()


# function to show the final score and rank
def displayResults():
    quiz_frame.pack_forget()
    result_frame.pack(fill="both", expand=True)

    # decide the rank based on the final score
    if score >= 90:
        rank = "A+"
    elif score >= 80:
        rank = "A"
    elif score >= 70:
        rank = "B"
    elif score >= 60:
        rank = "C"
    elif score >= 50:
        rank = "D"
    else:
        rank = "F"

    final_score_label.config(text="Your score: " + str(score) + " / 100")
    rank_label.config(text="Rank: " + rank)


# tkinter gui codes

# creates the output window
quizwin = tk.Tk()
quizwin.title("Maths Quiz")
quizwin.geometry("400x450")
quizwin.resizable(0, 0)
quizwin.configure(bg=bg)

# checks if the icon file exists
icon_file = Path(__file__).parent / "maths.ico"

# looks for the icon file aside from the expected path
if not icon_file.exists():
    icon_file = Path(__file__).parent / "files" / "maths.ico"

if icon_file.exists():
    quizwin.iconbitmap(str(icon_file))

# the three frames/screens for the app
menu_frame = tk.Frame(quizwin, bg=bg)
quiz_frame = tk.Frame(quizwin, bg=bg)
result_frame = tk.Frame(quizwin, bg=bg)

# menu screen gui
main_title = tk.Label(menu_frame, text="Maths Quiz", font=("Georgia", 22, "bold"), bg=bg, fg=light_text)
main_title.pack(pady=(40, 10))

difficulty_label = tk.Label(menu_frame, text="DIFFICULTY LEVEL", font=("Georgia", 13, "bold"), bg=light_green, fg=dark_olive, width=25, height=2)
difficulty_label.pack(pady=20)

easy_button = tk.Button(menu_frame, text="1. Easy", command=lambda: startQuiz(1), bg=purple, fg="white", activebackground=dark_purple, activeforeground="white", width=20)
easy_button.pack(pady=5)

moderate_button = tk.Button(menu_frame, text="2. Moderate", command=lambda: startQuiz(2), bg=purple, fg="white", activebackground=dark_purple, activeforeground="white", width=20)
moderate_button.pack(pady=5)

advanced_button = tk.Button(menu_frame, text="3. Advanced", command=lambda: startQuiz(3), bg=purple, fg="white", activebackground=dark_purple, activeforeground="white", width=20)
advanced_button.pack(pady=5)

quit_button = tk.Button(menu_frame, text="Quit", command=quizwin.destroy, bg=olive, fg="white", activebackground=text, activeforeground="white", width=20)
quit_button.pack(pady=(25, 5))

# quiz screen gui
progress_label = tk.Label(quiz_frame, text="", font=("Georgia", 13, "bold"), bg=bg, fg=light_text)
progress_label.pack(pady=(30, 5))

score_label = tk.Label(quiz_frame, text="", font=("Georgia", 12), bg=bg, fg=light_text)
score_label.pack(pady=5)

# the question is the main focus so it gets the purple card
question_label = tk.Label(quiz_frame, text="", font=("Georgia", 24, "bold"), bg=light_purple, fg=dark_purple, height=2)
question_label.pack(padx=30, pady=20, fill="x")

# the answer box is purple too so it matches the question card
answer_entry = tk.Entry(quiz_frame, font=("Georgia", 16), justify="center", width=12, bg=light_purple, fg=dark_purple, insertbackground=dark_purple, relief="flat", highlightthickness=2, highlightbackground=purple, highlightcolor=dark_purple)
answer_entry.pack(pady=10)

# pressing enter does the same thing as the submit button
answer_entry.bind("<Return>", lambda event: submitAnswer())

submit_button = tk.Button(quiz_frame, text="Submit", command=submitAnswer, bg=purple, fg="white", activebackground=dark_purple, activeforeground="white", width=20)
submit_button.pack(pady=5)

feedback_label = tk.Label(quiz_frame, text="", font=("Georgia", 12), bg=bg, fg=light_text, wraplength=320, height=3)
feedback_label.pack(pady=10)

# results screen gui
result_title = tk.Label(result_frame, text="Congrats, Quiz completed!", font=("Georgia", 22, "bold"), bg=bg, fg=light_text)
result_title.pack(pady=(50, 20))

final_score_label = tk.Label(result_frame, text="", font=("Georgia", 16, "bold"), bg=light_green, fg=text, width=25, height=2)
final_score_label.pack(pady=10)

rank_label = tk.Label(result_frame, text="", font=("Georgia", 16, "bold"), bg=light_purple, fg=dark_purple, width=25, height=2)
rank_label.pack(pady=10)

retry_label = tk.Label(result_frame, text="Test your maths skill again?", font=("Georgia", 12), bg=bg, fg=light_text)
retry_label.pack(pady=(20, 5))

retry_button = tk.Button(result_frame, text="Retry", command=displayMenu, bg=purple, fg="white", activebackground=dark_purple, activeforeground="white", width=20)
retry_button.pack(pady=5)

result_quit_button = tk.Button(result_frame, text="Quit", command=quizwin.destroy, bg=olive, fg="white", activebackground=text, activeforeground="white", width=20)
result_quit_button.pack(pady=5)

# prioritizes the menu in the display order
displayMenu()

quizwin.mainloop()