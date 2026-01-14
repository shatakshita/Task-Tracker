import csv

# ---------- Title ----------
title = "📋 Task Tracker 📋"
print(title.center(90))
main_statement = "What are you planning to do?"
print(main_statement.center(94))


# ---------- Display tasks neatly ----------
def show_tasks(rows):
    print("Index  Task                 Due Date    Priority  Status")
    print("--------------------------------------------------------")
    for i in range(len(rows)):
        print(i,
              rows[i][0].ljust(20),   # Task                 #ljust=aligns text to left
              rows[i][1].ljust(12),   # Due Date
              rows[i][2].ljust(8),    # Priority
              rows[i][3])             # Status


# ---------- View Tasks ----------
def view_tasks():
    f = open("TaskTracker.csv", "r", newline="")
    reader = csv.reader(f)
    rows = list(reader)
    f.close()

    print("\nYour current tasks:")
    show_tasks(rows)


# ---------- Task Functions ----------
def update_task():
    f = open("TaskTracker.csv", "r", newline="")
    reader = csv.reader(f)
    rows = list(reader)
    f.close()

    print("Current tasks:")
    show_tasks(rows)

    num = int(input("Enter the number of the task you want to update: "))
    new_task = input("Enter new task: ")
    new_due = input("Enter new due date (DD-MM-YYYY): ")
    new_priority = input("Enter new priority (High/Medium/Low): ")
    new_status = input("Enter new status (Pending/Done): ")

    rows[num][0] = new_task
    rows[num][1] = new_due
    rows[num][2] = new_priority
    rows[num][3] = new_status

    f = open("TaskTracker.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    print("✅ Task updated successfully.")


def add_task():
    new_task = input("Enter new task: ")
    new_due = input("Enter due date (DD-MM-YYYY): ")
    new_priority = input("Enter priority (High/Medium/Low): ")
    new_status = input("Enter status (Pending/Done): ")

    f = open("TaskTracker.csv", "a", newline="")
    writer = csv.writer(f)
    writer.writerow([new_task, new_due, new_priority, new_status])
    f.close()

    print("✅ New task added successfully.")


def delete_task():
    f = open("TaskTracker.csv", "r", newline="")
    reader = csv.reader(f)
    rows = list(reader)
    f.close()

    print("Current tasks:")
    show_tasks(rows)

    num = int(input("Enter the number of the task you want to delete: "))
    del rows[num]

    f = open("TaskTracker.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    print("✅ Task deleted successfully.")


def update_due_date():
    f = open("TaskTracker.csv", "r", newline="")
    reader = csv.reader(f)
    rows = list(reader)
    f.close()

    print("Current tasks:")
    show_tasks(rows)

    num = int(input("Enter the number of the task whose due date you want to update: "))
    new_due = input("Enter the new due date (DD-MM-YYYY): ")
    rows[num][1] = new_due

    f = open("TaskTracker.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    print("✅ Due date updated successfully.")


def update_priority():
    f = open("TaskTracker.csv", "r", newline="")
    reader = csv.reader(f)
    rows = list(reader)
    f.close()

    print("Current tasks:")
    show_tasks(rows)

    num = int(input("Enter the number of the task whose priority you want to update: "))
    new_priority = input("Enter new priority (High/Medium/Low): ")
    rows[num][2] = new_priority

    f = open("TaskTracker.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    print("✅ Priority updated successfully.")


def update_status():
    f = open("TaskTracker.csv", "r", newline="")
    reader = csv.reader(f)
    rows = list(reader)
    f.close()

    print("Current tasks:")
    show_tasks(rows)

    num = int(input("Enter the number of the task whose status you want to update: "))
    new_status = input("Enter new status (Pending/Done): ")
    rows[num][3] = new_status

    f = open("TaskTracker.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    print("✅ Status updated successfully.")


# ---------- Main Menu ----------
def ask_command():
    ask = input("Choose an option: View, Task, Due Date, Priority, Status -> ")

    while True:
        try:
            if ask.lower() == "view":
                view_tasks()
                break

            elif ask.lower() == "task":
                ask_task = input("Do you want to update, add or delete a Task? ")

                if ask_task.lower() == "update":
                    update_task()
                elif ask_task.lower() == "add":
                    add_task()
                elif ask_task.lower() == "delete":
                    delete_task()
                else:
                    print("Invalid option.")
                break

            elif ask.lower() == "due date":
                ask_due = input("Do you want to update a due date? (yes/no): ")
                if ask_due.lower() == "yes":
                    update_due_date()
                break

            elif ask.lower() == "priority":
                ask_pr = input("Do you want to update a task’s priority? (yes/no): ")
                if ask_pr.lower() == "yes":
                    update_priority()
                break

            elif ask.lower() == "status":
                ask_st = input("Do you want to update a task’s status? (yes/no): ")
                if ask_st.lower() == "yes":
                    update_status()
                break

            else:
                print("Invalid choice.")
                break

        except:
            print("Something went wrong.")
            break


# ---------- Run Program ----------
while True:
    ask_command()
    finished = input("Are you finished? (yes/no): ")
    if finished.lower() == "yes":
        print("Thank you for using Task Tracker!")
        break
