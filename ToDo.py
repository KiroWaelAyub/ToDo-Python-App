TaskList=list(())
TaskCheck=list(())
while True:
    print (""" ----Hello in To-Do list----
    1- Add new task
    2- View task
    3- Remove task
    4- Mark task as done
    """)
    Input=int(input("Please enter the number of option you need:"))
    while True:
        if Input in (1,2,3,4):
            break
        else:
            Input=int(input("Please enter valid number:"))
    match Input:
        case 1:
            Task=input("\nPlease enter the task:")
            TaskList.append(Task)
            TaskCheck.append("(x)")
        case 2:
            if not TaskList:
                print ("There is no tasks yet")
            else:
                index=1
                for Task,State in zip(TaskList,TaskCheck):
                    print(f'{index}. {Task} {State}')
                    index=index+1
                print("\n")
        case 3:
            if not TaskList:
                print ("There is no tasks yet")
            else:
                index=1
                for Task,State in zip(TaskList,TaskCheck):
                    print(f'{index}. {Task} {State}')
                    index=index+1
                TaskRemoved=int(input("Enter the task you want to remove or 0 to return to main menu:"))
                print ("\n")
                while True:
                    if TaskRemoved>len(TaskList) or TaskRemoved<0:
                        TaskRemoved=int(input("Please enter a valid number of task you want to remove or 0 to return to main menu:"))
                    else:
                        break
                match TaskRemoved:
                    case 0:
                        pass
                    case _:
                        TaskList.pop(TaskRemoved-1)
                        TaskCheck.pop(TaskRemoved-1)
        case 4:
            index=1
            for Task,State in zip(TaskList,TaskCheck):
                    print(f'{index}. {Task} {State}')
                    index=index+1
            TaskChecked=int(input("Enter the task you want to mark as done or 0 to return to main menu:"))
            while True:
                if TaskChecked>len(TaskList) or TaskChecked<0:
                        TaskChecked=int(input("Please enter a valid number of task you want to remove or 0 to return to main menu:"))
                else:
                    break
            match TaskChecked:
                case 0:
                    pass
                case _:
                    if TaskCheck[TaskChecked-1] == "(✓)":
                        print("The task is already finished")
                    else:
                        TaskCheck[TaskChecked-1]="(✓)"