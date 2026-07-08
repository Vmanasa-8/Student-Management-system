from student import add_student, view_students, search_student, update_student, delete_student

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")

        add_student(name, age, course)
        print("✅ Student added successfully!")

    elif choice == "2":
        students = view_students()

        if not students:
            print("No students found.")
        else:
            print("\nStudent List:")
            for student in students:
                print(f"Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")

    elif choice == "3":
        name = input("Enter student name to search: ")
        student = search_student(name)

        if student:
            print(student)
        else:
            print("Student not found.")

    elif choice == "4":
        name = input("Enter student name to update: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")

        updated = update_student(name, age, course)

        if updated:
            print("✅ Student updated successfully!")
        else:
            print("Student not found.")

    elif choice == "5":
        name = input("Enter student name to delete: ")

        if delete_student(name):
            print("✅ Student deleted successfully!")
        else:
            print("Student not found.")

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice. Please try again.")
