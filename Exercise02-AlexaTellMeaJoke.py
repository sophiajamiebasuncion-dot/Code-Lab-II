# import tkinter module as tk to make tkinter codes shorter
import tkinter as tk
import random
from pathlib import Path

# theme of the app
bg = "#E8EEDC"
light_green = "#F5F7EF"
olive = "#87966A"
dark_olive = "#536442"
text = "#34432D"

# global variables to be used
displayed_joke = None
jokes = []


# function for reading the random jokes txt file
def getJokes():
    jokes_list = []
    jokes_folder = Path(__file__).parent
    jokes_file = jokes_folder / "randomJokes.txt"

    # if the file isn't next to this program, check the files folder
    if not jokes_file.exists():
        jokes_file = jokes_folder / "files" / "randomJokes.txt"

    if jokes_file.exists():
        with open(jokes_file, "r", encoding="utf-8-sig") as file:
            for line in file:
                line = line.strip()

                # the setup and punchline are split at the question mark
                if "?" in line:
                    joke_setup, punchline = line.split("?", 1)
                    joke_setup = joke_setup.strip() + "?"
                    punchline = punchline.strip()
                    jokes_list.append((joke_setup, punchline))
    else:
        print("randomJokes.txt file could not be found.")

    return jokes_list


# function to pick a random joke 
def newJoke():
    global displayed_joke

    if len(jokes) > 0:
        displayed_joke = random.choice(jokes)
        setup_label.config(text=displayed_joke[0])
        punchline_label.config(text="")  # clear the old punchline
        punchline_button.config(state="normal")


# function to show the punchline under the joke setup
def showPunchline():
    if displayed_joke is not None:
        punchline_label.config(text=displayed_joke[1])


# get the jokes from the file
jokes = getJokes()

# tkinter gui codes
# creates the output window
jokeswin = tk.Tk()
jokeswin.title("Alexa Tell Me a Joke")
jokeswin.geometry("400x450")
jokeswin.resizable(0, 0)
jokeswin.configure(bg=bg)
# checks if the icon file exists
icon_file = Path(__file__).parent / "joker.ico"

# looks for the icon file aside from the expected path
if not icon_file.exists():
    icon_file = Path(__file__).parent / "files" / "joker.ico"

if icon_file.exists():
    jokeswin.iconbitmap(str(icon_file))

# main title label
title = tk.Label(jokeswin, text="Joke-telling Assistant", font=("Georgia", 18, "bold"), bg=bg, fg=dark_olive)
title.pack(pady=20)

# joke setup label 
setup_label = tk.Label(jokeswin, text="Ask Alexa for a Joke!", font=("Georgia", 13, "bold"), bg=light_green, fg=text, wraplength=320, height=4)
setup_label.pack(padx=30, pady=10, fill="x")

# label for the punchline
punchline_label = tk.Label(jokeswin, text="", font=("Georgia", 12), bg=light_green, fg=dark_olive, wraplength=320, height=3)
punchline_label.pack(padx=30, pady=10, fill="x")

# all the interactive buttons
joke_button = tk.Button(jokeswin, text="Alexa tell me a Joke", command=newJoke, bg=olive, fg="white", width=20)
joke_button.pack(pady=5)

punchline_button = tk.Button(jokeswin, text="Show Punchline", command=showPunchline, bg=olive, fg="white", width=20, state="disabled")
punchline_button.pack(pady=5)

next_button = tk.Button(jokeswin, text="Next Joke", command=newJoke, bg=olive, fg="white", width=20)
next_button.pack(pady=5)

quit_button = tk.Button(jokeswin, text="Quit", command=jokeswin.destroy, bg=dark_olive, fg="white", width=20)
quit_button.pack(pady=5)

jokeswin.mainloop()