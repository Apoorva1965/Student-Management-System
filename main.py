from database import connect, create_table


def add_student():
    conn = connect()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    email = input("Enter Email: ")

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
        (sid, name, age, course, email)
    )

    conn.commit()
    conn.close()

    print("Student added successfully!")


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

    sid = int(input("Enter Student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?", (sid,)
    )

    student = cursor.fetchone()

    if student:
        print(student)
    else:
        print("Student not found!")

    conn.close()


def update_student():
    conn = connect()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))
    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    course = input("Enter New Course: ")
    email = input("Enter New Email: ")

    cursor.execute("""
        UPDATE students
        SET name=?, age=?, course=?, email=?
        WHERE id=?
    """, (name, age, course, email, sid))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")

    conn.close()


def delete_student():
    conn = connect()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id=?", (sid,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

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