# Student Management System (Menu-driven)

students = []  # global list to store student data


def add_student():
    """Add a new student"""
    name = input("Enter student name: ")
    mark = int(input("Enter student mark: "))
    students.append({"name": name, "mark": mark})
    print(f"✅ Student {name} added successfully!\n")


def view_students():
    """View all students"""
    if not students:
        print("❌ No student records found.\n")
        return

    print("\n=== List of Students ===")
    for i, s in enumerate(students, start=1):
        print(f"{i}. Name: {s['name']}, Mark: {s['mark']}")
    print()


def search_student():
    """Search student by name"""
    name = input("Enter student name to search: ")
    found = [s for s in students if s['name'].lower() == name.lower()]

    if found:
        for s in found:
            print(f"✅ Found: Name: {s['name']}, Mark: {s['mark']}\n")
    else:
        print("❌ Student not found.\n")


def delete_student():
    """Delete student by name"""
    name = input("Enter student name to delete: ")
    global students
    students = [s for s in students if s['name'].lower() != name.lower()]
    print(f"🗑️ Student {name} deleted (if existed).\n")


def find_topper():
    """Find student with highest marks"""
    if not students:
        print("❌ No students to evaluate.\n")
        return
    topper = max(students, key=lambda x: x['mark'])
    print(f"🏆 Topper: {topper['name']} with {topper['mark']} marks\n")


def menu():
    """Main menu loop"""
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Find Topper")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            find_topper()
        elif choice == "6":
            print("👋 Exiting Student Management System. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")


if __name__ == "__main__":
    menu()
