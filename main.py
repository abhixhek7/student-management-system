from student_manager import Student_Manager

manager = Student_Manager()

while True:

    print("1.Add Student")
    print("2.View Students")
    print("3.Search Student")
    print("4.Update GPA")
    print("5.Delete Student")
    print("6. Search Student By Name")
    print("7. Update Attendance")
    print("8. Sort Students By GPA")
    print("9. Top Performer")
    print("10. Average GPA")
    print("11. Student Ranking")
    print("12. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Name: ")
        age = int(input("Age: "))
        department = input("Department: ")
        attendance = float(input("Attendance: "))
        gpa = float(input("GPA: "))

        manager.add_student(name,age,department,attendance,gpa)


    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        student_id = int(input("ID: "))
        manager.search_student(student_id)

    elif choice == "4":
        student_id = int(input("ID: "))
        gpa = float(input("New GPA: "))

        manager.update_gpa(student_id, gpa)

    elif choice == "5":
        student_id = int(input("ID: "))
        manager.delete_student(student_id)

    elif choice == "6":
        name = input("Enter Name: ")
        manager.search_by_name(name)

    elif choice == "7":
        student_id = int(input("Enter Student ID: "))
        attendance = float(input("Enter Attendance: "))
        manager.update_attendance(student_id, attendance)

    elif choice == "8":
        manager.sort_by_gpa()

    elif choice == "9":
        manager.top_performer()

    elif choice == "10":
        manager.average_gpa()

    elif choice == "11":
        manager.student_ranking()

    elif choice == "12":
        print("Exiting...")
        break

    else:
        print("Invalid Choice!")


    