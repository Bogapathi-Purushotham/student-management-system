import json
import os

DATA_FILE = "data.json"

# ---------------- Persistence ----------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_data(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=2)

# ---------------- Utilities ----------------
def find_by_roll(students, roll_no):
    for s in students:
        if s["roll_no"] == roll_no:
            return s
    return None

def print_table(rows):
    if not rows:
        print("No records found.")
        return
    print(f"{'Roll No':<10} {'Name':<20} {'Grade':<8} {'Age':<5}")
    print("-" * 50)
    for r in rows:
        print(f"{r['roll_no']:<10} {r['name']:<20} {r['grade']:<8} {r.get('age',''):<5}")
    print("-" * 50)

# ---------------- Actions ----------------
def add_student(students):
    print("\n--- Add Student ---")
    roll_no = input("Roll No (unique): ").strip()
    if not roll_no:
        print("Roll No cannot be empty.")
        return
    if find_by_roll(students, roll_no):
        print("Error: Roll No already exists.")
        return
    name = input("Name: ").strip()
    grade = input("Grade: ").strip()
    age = input("Age: ").strip()
    students.append({"roll_no": roll_no, "name": name, "grade": grade, "age": age})
    print("Student added successfully.")

def view_students(students):
    print("\n--- All Students ---")
    print_table(students)

def search_student(students):
    print("\n--- Search Student ---")
    roll_no = input("Enter Roll No: ").strip()
    s = find_by_roll(students, roll_no)
    if s:
        print_table([s])
    else:
        print("Student not found.")

def update_student(students):
    print("\n--- Update Student ---")
    roll_no = input("Enter Roll No: ").strip()
    s = find_by_roll(students, roll_no)
    if not s:
        print("Student not found.")
        return
    print("Press Enter to keep current value.")
    name = input(f"Name [{s['name']}]: ").strip()
    grade = input(f"Grade [{s['grade']}]: ").strip()
    age = input(f"Age [{s.get('age','')}]: ").strip()
    if name: s["name"] = name
    if grade: s["grade"] = grade
    if age: s["age"] = age
    print("Record updated.")

def delete_student(students):
    print("\n--- Delete Student ---")
    roll_no = input("Enter Roll No: ").strip()
    s = find_by_roll(students, roll_no)
    if not s:
        print("Student not found.")
        return
    confirm = input(f"Delete {s['name']} (Roll {s['roll_no']})? (y/N): ").lower()
    if confirm == "y":
        students.remove(s)
        print("Record deleted.")
    else:
        print("Cancelled.")

# ---------------- Main Menu ----------------
def main():
    students = load_data()
    while True:
        print("""
===============================
 Student Management System
===============================
1) Add Student
2) View All
3) Search by Roll No
4) Update
5) Delete
6) Save & Exit
""")
        choice = input("Choose (1-6): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            save_data(students)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()
