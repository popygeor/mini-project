import json

def save_tasks(tasks):
    with open ("tasks.json", 'w') as file:
        json.dump(tasks, file)

def load_tasks():
    try:
        with open ("tasks.json", 'r') as file:
            return (json.load(file))
    except FileNotFoundError:
        return[]

tasks = load_tasks()

def main ():
    while True:
        print("Task Manager\n")
        print("1.Add new task\n")
        print("2.View tasks\n")
        print("3.Delete task\n")
        print("4.Complete task\n")
        print("5.Finish\n")

        choice = input("Choose from 1 to 5: ")

        if choice == '1':
            cont = input("Write the content of the new task: ")
            pr = input("Write the priority level of the task high/medium/low: ")
            dline = input("Write the deadline of the task in hours: ")

            new_task = {
                "task_num" : len(tasks) +1,
                "content" : cont,
                "completed" : False,
                "priority" : pr,
                "deadline" : dline
            }

            tasks.append(new_task)
            save_tasks(tasks)

            print("The new task is added")

        elif choice == '2':
            if not tasks:
                print("The task manager is empty")
            else:
                answer = input("Do you want to view all/highpriority/completed/uncompleted/lowdeadline?: ")
                if answer == 'all' :
                    print ("\n Tasks: \n")
                    for i in tasks:
                        print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}")
                elif answer == 'highpriority':
                    print ("\n Tasks: \n")
                    for i in tasks:
                        if i['priority'] == 'high' :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}")
                elif answer == 'completed':
                    print ("\n Tasks: \n")
                    for i in tasks:
                        if i['completed'] == True :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}")
                elif answer == 'uncompleted':
                    print ("\n Tasks: \n")
                    for i in tasks:
                        if i['completed'] == False :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}")
                elif answer == 'lowdeadline':
                    print ("\n Tasks: \n")
                    for i in tasks:
                        if i['deadline'] < 24 :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}")
        elif choice == '3':
            if not tasks:
                print("The task manager id empty")
            else:
                task_num = int (input("Give the task number to be deleted: "))
                delete_task = None
                for i in tasks:
                    if i["task_num"] == task_num :
                        delete_task = i
                        break
                if delete_task != None:
                    tasks.remove(delete_task)
                    save_tasks(tasks)
                    print("deleted")
                else:
                    print("No task found with this number")

        elif choice == '4':
            if not tasks:
                print("The task manager is empty")
            else:
                task_num = int (input("Give the task number to be completed: "))
                found = False

                for i in tasks:
                    if i["task_num"] == task_num:
                        i["completed"] = True
                        found = True
                        save_tasks(tasks)
                        break
                if not found:
                    print("No task with this number")
        elif choice == '5':
            print("Finish")
            break
        else:
            print("Wrong choice")

main()





