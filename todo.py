tasks = []


def show_menu():
    print("--- TO-DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")


show_menu()


while True:
    choice = int(input("Enter the number of your choice: "))
    print("Your choice is " + str(choice))
    if choice == 1:
        tasks.append(input(("Enter your task: ")))
        print("Task Added!!")  
    elif choice == 2:
        for task in tasks:
            print(task)
    elif choice == 3:
        if not tasks:
            print("No tasks to remove")
        else:
            for index, task in enumerate(tasks, start=1):
                print(index, task)
            number = int(input("Input the number you would like to remove"))    
            if number < 1 or number > len(tasks):
                print("INVALID NUMBER") 
            else:    
                tasks.pop(number - 1)      
    elif choice == 4:
        break         