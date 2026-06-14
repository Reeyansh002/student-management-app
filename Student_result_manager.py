student = {}

while True:
    print("------STUDENT MANAGER APP-------")
    print("1, Add Student")
    print("2, View Student")
    print("3, Check Result")
    print("4, Search Student")
    print("5, Exit")

    Choice = input("Enter your choice")


    #Add Student
    if Choice == "1":
        name = input("Enter student name :")
        marks = int(input("enter marks :"))
        student [name] = marks
        print(name,"Succesfully added!")
    
    #View Students
    elif Choice == "2":
        if not student:
            print("No Student Found:")
        else:
            for name , marks in student.items():
                print(name ,":", marks)

    #Check Result
    elif Choice == "3":
        name = input("Enter student name:")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("pass")
            else:
                print("fail")

        else:
            print("student Not found")

    
    #Search Student
    elif Choice == "4":
        name = input("enter Student name:")
        if name in student:
            print(name,":",student(name))
        else:
            print("Student not found")
        

    #Exit
    elif Choice == "5":
        print("Exiting........")
        break


    else:
        print("Invalid--Input")






