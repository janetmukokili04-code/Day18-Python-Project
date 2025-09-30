# student_record.py

def add_student(name, age, major):
    with open("records.txt", "a") as file:
        file.write(f"{name},{age},{major}\n")

def view_students():
    try:
        with open("records.txt", "r") as file:
            print("Student Records:")
            for line in file:
                name, age, major = line.strip().split(",")
                print(f"Name: {name}, Age: {age}, Major: {major}")
    except FileNotFoundError:
        print("No records found.")

# Add students
add_student("Alice", 20, "Computer Science")
add_student("Bob", 21, "Mechanical Engineering")
add_student("Clara", 22, "Information Technology")
add_student("David", 19, "Electrical Engineering")
add_student("Eva", 23, "Data Science")

# View records
view_students()
