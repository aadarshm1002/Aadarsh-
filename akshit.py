# Akshit: task management using Python functions
from sarthak import subjects, tasks, task_subjects, priorities, deadlines, statuses


def add_task():
    if len(subjects) == 0:
        print("Add a subject first.")
    else:
        name = input("Task name: ")
        subject = input("Subject (exact name): ")
        priority = input("Priority High/Medium/Low [Medium]: ").title()
        deadline = input("Deadline DD-MM-YYYY (optional): ")

        if priority == "":
            priority = "Medium"

        if name == "":
            print("Task name cannot be empty.")
        elif subject not in subjects:
            print("Subject not found.")
        elif priority not in ["High", "Medium", "Low"]:
            print("Invalid priority.")
        else:
            tasks.append(name)
            task_subjects.append(subject)
            priorities.append(priority)
            deadlines.append(deadline)
            statuses.append("Pending")
            print("Task created. ID:", len(tasks))


def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i in range(len(tasks)):
            print(i + 1, tasks[i], "|", task_subjects[i], "|",
                  priorities[i], "|", deadlines[i], "|", statuses[i])


def complete_task():
    view_tasks()
    if len(tasks) > 0:
        task_id = input("Task ID to complete: ")
        found = False
        for i in range(len(tasks)):
            if task_id == str(i + 1):
                statuses[i] = "Completed"
                found = True
        if found:
            print("Marked completed.")
        else:
            print("Task ID not found.")
