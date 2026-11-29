# Sarthak: subject management and data structures

# Data structures: lists shared by all files
subjects = []
tasks = []
task_subjects = []
priorities = []
deadlines = []
statuses = []


def add_subject():
    subject = input("Subject name: ")
    if subject == "":
        print("This field cannot be empty.")
    elif subject in subjects:
        print("Subject already exists.")
    else:
        subjects.append(subject)
        print("Subject added.")


def view_subjects():
    if len(subjects) == 0:
        print("No subjects yet.")
    else:
        for subject in subjects:
            print("-", subject)
