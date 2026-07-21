from todos import add_task, list_tasks, remove_task, complete_task

while True:
    print("1. Add Task \n2. List Tasks \n3. Remove Task \n4. Complete Task \n5. Exit")
    select_option = input("Select an option: ")
    if select_option == "1":
        add_task()
    elif select_option == "2":
        list_tasks()
    elif select_option == "3":
        remove_task()
    elif select_option == "4":
        complete_task()
    else:
        break
