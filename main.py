import re
from database import connect, create_table

def add_student():
    conn = connect()
    cursor = conn.cursor()

    try:
        sid = int(input("Enter Student ID: "))

        cursor.execute("SELECT id FROM students WHERE id=?", (sid,))

        if cursor.fetchone():
            print("Student ID already exists!")
            conn.close()
            return

        name = input("Enter Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            conn.close()
            return

        age = int(input("Enter Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            conn.close()
            return

        email = input("Enter Email: ").strip()

        if not re.match(r"^[\w.-]+@[\w.-]+\.\w+$", email):
            print("Invalid email address!")
            conn.close()
            return

        course = input("Enter Course: ")

        cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
            (sid, name, age, course, email)
        )

        conn.commit()
        print("Student added successfully!")

    except ValueError:
        print("Please enter a valid number!")

    finally:
        conn.close()



def view_students():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    for student in students:
        print(student)

    conn.close()


def search_student():
    conn = connect()
    cursor = conn.cursor()

    try:
        sid = int(input("Enter Student ID: "))

        cursor.execute(
            "SELECT * FROM students WHERE id=?", (sid,)
        )

        student = cursor.fetchone()

        if student:
            print("\nStudent Details:")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Course:", student[3])
            print("Email:", student[4])
        else:
            print("Student not found!")

    except ValueError:
        print("Please enter a valid Student ID!")

    finally:
        conn.close()

def view_students():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        print("\n----- Student Records -----")

        for student in students:
            print("----------------------")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Course:", student[3])
            print("Email:", student[4])
    else:
        print("No student records found!")

    conn.close()        

def update_student():
    conn = connect()
    cursor = conn.cursor()

    try:
        sid = int(input("Enter Student ID: "))

        cursor.execute(
            "SELECT * FROM students WHERE id=?", (sid,)
        )

        student = cursor.fetchone()

        if not student:
            print("Student not found!")
            return

        name = input("Enter New Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        age = int(input("Enter New Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        course = input("Enter New Course: ").strip()

        if not course:
            print("Course cannot be empty!")
            return

        email = input("Enter New Email: ").strip()

        if not re.match(r"^[\w.-]+@[\w.-]+\.\w+$", email):
            print("Invalid email address!")
            return

        cursor.execute("""
            UPDATE students
            SET name=?, age=?, course=?, email=?
            WHERE id=?
        """, (name, age, course, email, sid))

        conn.commit()

        print("Student updated successfully!")

    except ValueError:
        print("Please enter valid information!")

    finally:
        conn.close()
def delete_student():
    conn = connect()
    cursor = conn.cursor()

    try:
        sid = int(input("Enter Student ID: "))

        cursor.execute(
            "SELECT * FROM students WHERE id=?", (sid,)
        )

        student = cursor.fetchone()

        if student:
            confirm = input("Are you sure you want to delete? (yes/no): ")

            if confirm.lower() == "yes":
                cursor.execute(
                    "DELETE FROM students WHERE id=?", (sid,)
                )
                conn.commit()
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled!")
        else:
            print("Student not found!")

    except ValueError:
        print("Please enter a valid Student ID!")

    finally:
        conn.close()


create_table()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        view_students()

    elif choice == '3':
        search_student()

    elif choice == '4':
        update_student()

    elif choice == '5':
        delete_student()

    elif choice == '6':
        print("Thank you!")
        break

    else:
        print("Invalid choice!")