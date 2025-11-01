# SMART STUDENT MANAGEMENT SYSTEM

def main_menu():
    while True:
        print("\n==== SMART STUDENT MANAGEMENT SYSTEM ====")
        print("1. Add Student Record")
        print("2. View All Records")
        print("3. Search Student")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Analyze Records")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_all()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            analyze_data()
        elif choice == '7':
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice! Try again.")


# Add Student

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))

    with open("students.txt", "a") as file:
        file.write(f"{roll},{name},{marks}\n")

    print("Record added successfully!")


# View All Records

def view_all():
    try:
        with open("students.txt", "r") as file:
            data = file.readlines()
            if not data:
                print("No records found!")
                return
            print("\nRoll No | Name       | Marks")
            print("-" * 30)
            for line in data:
                roll, name, marks = line.strip().split(",")
                print(f"{roll:<8} | {name:<10} | {marks}")
    except FileNotFoundError:
        print("No data file found yet!")


# Search Student

def search_student():
    roll = input("Enter Roll No to search: ")
    found = False
    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if data[0] == roll:
                    print(f"Found: Roll No: {data[0]}, Name: {data[1]}, Marks: {data[2]}")
                    found = True
                    break
        if not found:
            print("Student not found!")
    except FileNotFoundError:
        print("No data file found!")


# Update Student

def update_student():
    roll = input("Enter Roll No to update: ")
    records = []
    updated = False

    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if data[0] == roll:
                    print("Record found. Enter new details:")
                    name = input("Enter new name: ")
                    marks = float(input("Enter new marks: "))
                    records.append(f"{roll},{name},{marks}\n")
                    updated = True
                else:
                    records.append(line)

        with open("students.txt", "w") as file:
            file.writelines(records)

        if updated:
            print("Record updated successfully!")
        else:
            print("Roll No not found!")
    except FileNotFoundError:
        print("No data file found!")


# Delete Student

def delete_student():
    roll = input("Enter Roll No to delete: ")
    records = []
    deleted = False

    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if data[0] != roll:
                    records.append(line)
                else:
                    deleted = True

        with open("students.txt", "w") as file:
            file.writelines(records)

        if deleted:
            print("Record deleted successfully!")
        else:
            print("Roll No not found!")
    except FileNotFoundError:
        print("No data file found!")


# Analyze Data

def analyze_data():
    try:
        with open("students.txt", "r") as file:
            data = [line.strip().split(",") for line in file.readlines()]
            if not data:
                print("No records to analyze!")
                return

            marks = [float(x[2]) for x in data]
            avg = sum(marks) / len(marks)
            top = max(marks)
            low = min(marks)

            print(f"\nTotal Students: {len(marks)}")
            print(f"Average Marks: {avg:.2f}")
            print(f"Highest Marks: {top}")
            print(f"Lowest Marks: {low}")

            # Grade insights
            grades = {"A": 0, "B": 0, "C": 0, "F": 0}
            for m in marks:
                if m >= 80:
                    grades["A"] += 1
                elif m >= 60:
                    grades["B"] += 1
                elif m >= 40:
                    grades["C"] += 1
                else:
                    grades["F"] += 1

            print("\nGrade Distribution:")
            for g, c in grades.items():
                print(f"{g}: {c}")
    except FileNotFoundError:
        print("No data file found!")


# Run the Program

if __name__ == "__main__":
    main_menu()
