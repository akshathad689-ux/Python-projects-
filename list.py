tasks = []

while True:
    print("📃---TO DO LIST---📃")
    print("1.Add new task")
    print("2.View tasks")
    print("3.Remove task")
    print("4.Exit")

    choice=input("Enter choice number: ")

    if choice=="1":
      task= input("Enter new task: ")
      tasks.append(task)
      print("Tasks added sucessfully ")

    elif choice=="2":
      print("your task")
      if len(tasks)==0:
         print("not yet entered")
      else:
         for i ,task in enumerate(tasks,start=1):
            print(f"{i}. {task}")

    elif choice=="3":
       print("Delete tasks")
       for i , task in enumerate(tasks,start=1):
          print(f"{i}.{task}")  
       delete=int(input("enter the task number: "))
       if  0 < delete <= len(tasks):
          removed = tasks.pop(delete - 1)
          print(f"'{removed}' removed")
       else:
          print("invalid")

    elif choice=="4":
       print("Exit") 
       break

    else: 
       print("Invalid")   
