import json
from colorama import Fore, Style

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
        color = Fore.GREEN + Style.BRIGHT
        print(color + "//////////////////////////")
        print("\n")
        print("Task Manager\n")
        print("1.Add new task\n")
        print("2.View tasks\n")
        print("3.Delete task\n")
        print("4.Complete task\n")
        print("5.Finish\n")

        print(Style.RESET_ALL, end ="")

        choice = input("Choose from 1 to 5: ")
        print("\n")

        if choice == '1':
            cont = input("Write the content of the new task: ")
            
            pr = input("Write the priority level of the task high/medium/low: ")
            
            while pr != 'high' and pr != 'medium' and pr != 'low' :
                color = Fore.RED + Style.BRIGHT
                print(color + "This option does not exist")
                print(Style.RESET_ALL, end ="")
                pr = input("Write the priority level of the task high/medium/low: ")

            dline = input("Write the deadline of the task in hours: ")

            while not dline.isdigit() :
                color = Fore.RED + Style.BRIGHT
                print(color + "This option does not exist")
                print(Style.RESET_ALL, end ="")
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
            color = Fore.GREEN + Style.BRIGHT
            print(color + "The new task is added")
            print(Style.RESET_ALL, end ="")

        elif choice == '2':
            if not tasks:
                color = Fore.RED + Style.BRIGHT
                print(color + "The task manager is empty")
                print(Style.RESET_ALL, end ="")
            else:
                answer = input("Do you want to view all / highpriority / completed / uncompleted / lowdeadline?: \n")
                if answer == 'all' :
                    print ("\n Tasks: \n")
                    found = 0
                    for i in tasks:
                        print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                        found = 1
                    if found == 0:
                        color = Fore.RED + Style.BRIGHT
                        print(color + "No tasks found")
                        print(Style.RESET_ALL, end ="")
                elif answer == 'highpriority':
                    print ("\n Tasks: \n")
                    found = 0
                    for i in tasks:
                        if i['priority'] == 'high' :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                            found = 1
                    if found == 0:
                        color = Fore.RED + Style.BRIGHT
                        print(color + "No tasks found")
                        print(Style.RESET_ALL, end ="")
                elif answer == 'completed':
                    print ("\n Tasks: \n")
                    found = 0
                    for i in tasks:
                        if i['completed'] == True :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                            found =1
                    if found == 0:
                        color = Fore.RED + Style.BRIGHT
                        print(color + "No tasks found")
                        print(Style.RESET_ALL, end ="")
                elif answer == 'uncompleted':
                    print ("\n Tasks: \n")
                    found =0
                    for i in tasks:
                        if i['completed'] == False :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                            found =1
                    if found == 0:
                        color = Fore.RED + Style.BRIGHT
                        print(color + "No tasks found")
                        print(Style.RESET_ALL, end ="")
                elif answer == 'lowdeadline':
                    print ("\n Tasks: \n")
                    found = 0
                    for i in tasks:
                        if int(i['deadline']) < 24 :
                            print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                            found =1
                    if found == 0:
                        color = Fore.RED + Style.BRIGHT
                        print(color + "No tasks found")
                        print(Style.RESET_ALL, end ="")
                else :
                    color = Fore.RED + Style.BRIGHT
                    print(color + "This option does not exist")
                    print(Style.RESET_ALL, end ="")

        elif choice == '3':
            if not tasks:
                print("The task manager id empty")
            else:
               
                for i in tasks:
                    print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                task_num = int (input("Give the task number to be deleted: "))
                delete_task = None
                for i in tasks:
                    if i["task_num"] == task_num :
                        delete_task = i
                        break
                if delete_task != None:
                    tasks.remove(delete_task)
                    counter = 1
                    for i in tasks:
                        i['task_num'] = counter
                        counter = counter + 1
                    save_tasks(tasks)
                    color = Fore.GREEN + Style.BRIGHT
                    print(color +"deleted")
                    print(Style.RESET_ALL, end ="")
                else:
                    color = Fore.RED + Style.BRIGHT
                    print(color + "No task found with this number")
                    print(Style.RESET_ALL, end ="")

        elif choice == '4':
            if not tasks:
                color = Fore.RED + Style.BRIGHT
                print(color + "The task manager is empty")
                print(Style.RESET_ALL, end ="")
            else:
                for i in tasks:
                    print(f"{i['task_num']} {i['content']} {i['completed']} {i['priority']} {i['deadline']}\n")
                task_num = int (input("Give the task number to be completed: "))
                found = False

                for i in tasks:
                    if i["task_num"] == task_num:
                        i["completed"] = True
                        found = True
                        save_tasks(tasks)
                        break
                if not found:
                    color = Fore.RED + Style.BRIGHT
                    print(color + "No task with this number")
                    print(Style.RESET_ALL, end ="")
        elif choice == '5':
            color = Fore.GREEN + Style.BRIGHT
            print(color + "Finish")
            print(Style.RESET_ALL, end ="")
            break
        else:
            color = Fore.RED + Style.BRIGHT
            print(color + "This option does not exist")
            print(Style.RESET_ALL, end ="")

main()