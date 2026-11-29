# Adarsh: progress calculations, analysis, testing and documentation
#
# StudySync keeps track of subjects and study tasks.
# How to run: keep all three files in one folder, then type: python adarsh.py
# Note: data is not saved after the program closes.
#
# Manual tests:
# 1. Add subject "Maths"        -> Subject added.
# 2. Add "Maths" again          -> Subject already exists.
# 3. Add a task under "Maths"   -> Task created. ID: 1
# 4. Complete task 1            -> Marked completed.
# 5. Progress report            -> Progress: 100 %
# 6. Enter choice 0             -> Invalid choice.
from sarthak import subjects, tasks, priorities, statuses, add_subject, view_subjects
from akshit import add_task, view_tasks, complete_task


def progress_report():
    total = len(tasks)
    done = statuses.count("Completed")
    print("Total tasks:", total)
    print("Completed:", done)
    print("Pending:", total - done)
    if total > 0:
        print("Progress:", round(done * 100 / total), "%")


def priority_analysis():
    print("High priority:", priorities.count("High"))
    print("Medium priority:", priorities.count("Medium"))
    print("Low priority:", priorities.count("Low"))


def study_summary():
    print("Total subjects:", len(subjects))
    print("Total tasks:", len(tasks))
    print("Completed tasks:", statuses.count("Completed"))


print("Welcome to StudySync!")

while True:
    print("\n========== STUDYSYNC ==========")
    print("1. Add Subject")
    print("2. View Subjects")
    print("3. Add Study Task")
    print("4. View Tasks")
    print("5. Mark Task Completed")
    print("6. Progress Report")
    print("7. Priority Analysis")
    print("8. Study Summary")
    print("9. Exit")

    choice = input("Choice (1-9): ")

    if choice == "1":
        add_subject()
    elif choice == "2":
        view_subjects()
    elif choice == "3":
        add_task()
    elif choice == "4":
        view_tasks()
    elif choice == "5":
        complete_task()
    elif choice == "6":
        progress_report()
    elif choice == "7":
        priority_analysis()
    elif choice == "8":
        study_summary()
    elif choice == "9":
        print("Thanks for using StudySync!")
        break
    else:
        print("Invalid choice. Enter 1-9.")
