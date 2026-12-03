# import tkinter module as tk to make tkinter codes shorter
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from pathlib import Path

# colour palette for the purple theme
deep_purple = "#2B1D4A"
plum = "#432F6E"
grape = "#5E4494"
violet = "#7F5FC0"
mauve = "#A68BD6"
lilac = "#CDBEEC"
lavender = "#EEE8FA"

# global list to store all student records
students = []

# find the student file
student_file = Path(__file__).parent / "studentMarks.txt"

if not student_file.exists():
    student_file = Path(__file__).parent / "files" / "studentMarks.txt"


# function for loading the student records from the text file
def getStudents():
    try:
        with open(student_file, "r") as file:
            lines = file.readlines()

        # skip the first line because it only contains the number of students
        for line in lines[1:]:
            if line.strip() != "":
                parts = line.strip().split(",")

                student = {
                    "code": int(parts[0]),
                    "name": parts[1],
                    "marks": [int(parts[2]), int(parts[3]), int(parts[4])],
                    "exam": int(parts[5])
                }

                students.append(student)

    except FileNotFoundError:
        messagebox.showerror("Error", "studentMarks.txt could not be found.")


# function to calculate the overall total out of 160
def overallTotal(student):
    return sum(student["marks"]) + student["exam"]


# function to calculate the overall percentage
def percentage(student):
    return overallTotal(student) / 160 * 100


# function to for deciding the grade using the percentage
def grade(percent):
    if percent >= 70:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"


# function to create buttons with the same style
def makeButton(parent, text, command, colour=grape, width=20):
    if colour == mauve:
        text_colour = deep_purple
    else:
        text_colour = "white"

    return tk.Button(parent, text=text, command=command, bg=colour, fg=text_colour, activebackground=lilac, activeforeground=deep_purple, relief="flat", font=("Georgia", 10), width=width, pady=7)


# function to show one screen and hide the others
def showFrame(frame):
    for screen in [menu_frame, output_frame, search_frame]:
        screen.pack_forget()

    frame.pack(fill="both", expand=True)


# function to display student records in the table
def showTable(title, student_list, show_summary=False):
    if len(student_list) == 0:
        messagebox.showinfo("No records", "There are no student records to show.")
        return

    output_title.config(text=title)

    # clear the old rows from the table
    student_table.delete(*student_table.get_children())

    for student in student_list:
        percent = percentage(student)

        # alternate the row colours to make the table easier to read
        if len(student_table.get_children()) % 2 == 0:
            row_colour = "even"
        else:
            row_colour = "odd"

        student_table.insert("", "end", tags=(row_colour,), values=(
            student["code"],
            student["name"],
            str(sum(student["marks"])) + " / 60",
            str(student["exam"]) + " / 100",
            str(round(percent, 2)) + "%",
            grade(percent)
        ))

    # adjust the table height depending on the number of students
    student_table.config(height=min(len(student_list), 10))

    # hide the summary unless all records are being shown
    summary_frame.pack_forget()

    if show_summary:
        average = sum(percentage(student) for student in students) / len(students)

        class_size_label.config(text="Students\n" + str(len(students)))
        average_label.config(text="Average\n" + str(round(average, 2)) + "%")

        summary_frame.pack(pady=(0, 8), before=output_back_button)

    showFrame(output_frame)


# function to search for a student by their name or number
def submitSearch():
    search = search_entry.get().strip().lower()

    for student in students:
        if str(student["code"]) == search or student["name"].lower() == search:
            showTable("Student Record", [student])
            return

    messagebox.showerror("Error", "No student was found with that name or number.")


# function to fill the search box when a student is selected
def selectFromList(event):
    if student_listbox.curselection():
        selected = student_listbox.curselection()[0]
        search_entry.delete(0, "end")
        search_entry.insert(0, students[selected]["code"])


# function to show the student with the highest total score
def showHighest():
    if len(students) > 0:
        highest = max(students, key=overallTotal)
        showTable("Highest Total Score", [highest])
    else:
        messagebox.showinfo("No records", "There are no student records to show.")


# function to show the student with the lowest total score
def showLowest():
    if len(students) > 0:
        lowest = min(students, key=overallTotal)
        showTable("Lowest Total Score", [lowest])
    else:
        messagebox.showinfo("No records", "There are no student records to show.")


# tkinter gui codes

# create the main window
managerwin = tk.Tk()
managerwin.title("Student Manager")
managerwin.geometry("540x460")
managerwin.resizable(0, 0)
managerwin.configure(bg=plum)

# check if the icon file exists
icon_file = Path(__file__).parent / "manager.ico"

if not icon_file.exists():
    icon_file = Path(__file__).parent / "files" / "manager.ico"

if icon_file.exists():
    managerwin.iconbitmap(str(icon_file))


# style of the student records table
table_style = ttk.Style()
table_style.theme_use("clam")
table_style.configure("Treeview", background=lavender, fieldbackground=lavender, foreground=deep_purple, rowheight=23, font=("Georgia", 9), borderwidth=0)
table_style.configure("Treeview.Heading", background=grape, foreground="white", font=("Georgia", 9, "bold"), relief="flat", padding=4)
table_style.map("Treeview.Heading", background=[("active", violet)])
table_style.map("Treeview", background=[("selected", violet)])


# create the three frames/screens
menu_frame = tk.Frame(managerwin, bg=plum)
output_frame = tk.Frame(managerwin, bg=plum)
search_frame = tk.Frame(managerwin, bg=plum)


# menu screen gui
main_title = tk.Label(menu_frame, text="Student Manager", font=("Georgia", 20, "bold"), bg=deep_purple, fg=lavender, pady=20)
main_title.pack(fill="x")

menu_label = tk.Label(menu_frame, text="MAIN MENU", font=("Georgia", 12, "bold"), bg=lilac, fg=deep_purple, width=28, pady=7)
menu_label.pack(pady=(38, 22))

# the grid puts the menu buttons into two columns
button_grid = tk.Frame(menu_frame, bg=plum)
button_grid.pack(pady=5)

makeButton(button_grid, "1. View all records", lambda: showTable("All Student Records", students, True)).grid(row=0, column=0, padx=8, pady=10)
makeButton(button_grid, "2. View one student", lambda: showFrame(search_frame)).grid(row=0, column=1, padx=8, pady=10)
makeButton(button_grid, "3. Highest score", showHighest, violet).grid(row=1, column=0, padx=8, pady=10)
makeButton(button_grid, "4. Lowest score", showLowest, violet).grid(row=1, column=1, padx=8, pady=10)
makeButton(menu_frame, "Quit", managerwin.destroy, mauve, 14).pack(pady=25)


# output screen gui
output_title = tk.Label(output_frame, text="", font=("Georgia", 14, "bold"), bg=deep_purple, fg=lavender, pady=8)
output_title.pack(fill="x")

# places the table and scrollbar together
table_box = tk.Frame(output_frame, bg=plum)
table_box.pack(padx=10, pady=10)

student_table = ttk.Treeview(table_box, columns=(0, 1, 2, 3, 4, 5), show="headings")

# set the column headings and widths
headings = [
    ("Number", 65, "center"),
    ("Name", 125, "w"),
    ("Coursework", 85, "center"),
    ("Exam", 65, "center"),
    ("Overall", 70, "center"),
    ("Grade", 50, "center")
]

for i in range(len(headings)):
    student_table.heading(i, text=headings[i][0])
    student_table.column(i, width=headings[i][1], anchor=headings[i][2])

# set the two row colours
student_table.tag_configure("even", background=lavender)
student_table.tag_configure("odd", background=lilac)
student_table.pack()


# summary cards for the class size and average percentage
summary_frame = tk.Frame(output_frame, bg=plum)

class_size_label = tk.Label(summary_frame, font=("Georgia", 10, "bold"), bg=violet, fg="white", width=14, pady=5)
class_size_label.grid(row=0, column=0, padx=4)

average_label = tk.Label(summary_frame, font=("Georgia", 10, "bold"), bg=mauve, fg=deep_purple, width=14, pady=5)
average_label.grid(row=0, column=1, padx=4)

output_back_button = makeButton(output_frame, "Back to Menu", lambda: showFrame(menu_frame), mauve, 14)
output_back_button.pack(pady=(0, 10))


# individual student search screen
search_title = tk.Label(search_frame, text="View Student", font=("Georgia", 14, "bold"), bg=deep_purple, fg=lavender, pady=8)
search_title.pack(fill="x")

search_label = tk.Label(search_frame, text="Enter a name or number, or pick from the list", font=("Georgia", 9), bg=plum, fg=lilac)
search_label.pack(pady=(12, 3))

search_entry = tk.Entry(search_frame, font=("Georgia", 11), justify="center", width=19, bg=lavender, fg=deep_purple, insertbackground=deep_purple, relief="flat", highlightthickness=1, highlightbackground=mauve, highlightcolor=violet)
search_entry.pack(pady=3)

# pressing enter also searches for the student
search_entry.bind("<Return>", lambda event: submitSearch())

student_listbox = tk.Listbox(search_frame, font=("Georgia", 9), height=8, width=28, bg=lilac, fg=deep_purple, selectbackground=violet, relief="flat", highlightthickness=0, activestyle="none")
student_listbox.pack(pady=7)

# clicking a student fills the search box
student_listbox.bind("<<ListboxSelect>>", selectFromList)

# double clicking a student searches for them
student_listbox.bind("<Double-Button-1>", lambda event: submitSearch())

# place the search buttons next to each other
search_buttons = tk.Frame(search_frame, bg=plum)
search_buttons.pack(pady=3)

makeButton(search_buttons, "Search", submitSearch, width=13).grid(row=0, column=0, padx=4)
makeButton(search_buttons, "Back to Menu", lambda: showFrame(menu_frame), mauve, 13).grid(row=0, column=1, padx=4)


# load the student records and fill the list
getStudents()

for student in students:
    student_listbox.insert("end", str(student["code"]) + " - " + student["name"])

# show the main menu when the program starts
showFrame(menu_frame)

managerwin.mainloop()