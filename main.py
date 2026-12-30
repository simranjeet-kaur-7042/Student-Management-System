
from student_manager import StudentManager


def main():

    manager = StudentManager()

    while True:

        print("\n========== STUDENT RECORD MANAGEMENT SYSTEM ==========")

        print("1. Admin Login")
        print("2. Add Student")
        print("3. View All Students")
        print("4. Search Student")
        print("5. Update Student")
        print("6. Delete Student")
        print("7. Calculate Average Marks")
        print("8. Exit")
        print("9. Export Students to CSV")
        print("10. Add Teacher")
        print("11. View Teachers")

        print("======================================================")

        try:

            choice = int(input("Enter your choice: "))

            if choice == 1:
                manager.admin_login()

            elif choice == 2:
                manager.add_student()

            elif choice == 3:
                manager.view_students()

            elif choice == 4:
                manager.search_student()

            elif choice == 5:
                manager.update_student()

            elif choice == 6:
                manager.delete_student()

            elif choice == 7:
                manager.calculate_average()

            elif choice == 8:
                print("Thank you for using Student Management System!")
                break

            elif choice == 9:
                manager.export_csv()

            elif choice == 10:
                manager.add_teacher()

            elif choice == 11:
                manager.view_teachers()

            else:
                print("Invalid choice! Please select 1-11.")

        except ValueError:
            print("Please enter a valid numeric choice.")


if __name__ == "__main__":
    main()
