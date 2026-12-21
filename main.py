students = []

while True:

    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Students")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add Student")
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        course = input("Enter Student course: ")
        student = {"name": name, "age": age, "course": course}
        students.append(student)
        print(students)
        print("Student added successfully")
        print("Name:", name)
        print("age:", age)
        print("course:", course)
    elif choice == "2":
        print("View Students")
        if not students:
                    print("No students found")
        else:
            for student in students:
                print("Student Name: "+student["name"])
                print("Age: "+student["age"])
                print("Course: "+student["course"])
                print("-----")
    elif choice == "3":
        print("Search Students")
        search_name = input("Enter student name to search: ")
        found = False
        for student in students:
            if student["name"] == search_name:
                print(student["name"])
                print(student["age"])
                print(student["course"])
                print("-----")
                found = True
        if not found:
            print("Student not found")
    elif choice == "4":
        print("Update Student")
        update_name = input("Enter a student name to upadte: ")
        found = False
        for student in students:
            if student["name"] == update_name:
                new_name = input("enter a new name:")
                new_age = input("enter a new age:")
                new_course = input("enter a new course:")
                student["name"] = new_name
                student["age"] = new_age
                student["course"] = new_course
                found = True
                print("Student updated successfully")
        if not found:
                print("Student not found")
        
    elif choice == "5":
        print("Delete Student")
        delete_name = input("Enter student name to delete: ")
        found = False
        for student in students:
            if student["name"] == delete_name:
                students.remove(student)
                found = True
                print("Student deleted successfully")
                break
        if not found:
                print("Student does not exist")    
    elif choice == "6":
        print("Exitisting student management system")
        break
    else:
        print("Invalid choice")

