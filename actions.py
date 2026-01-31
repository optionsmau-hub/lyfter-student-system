# actions.py

Subjects = ["English", "Spanish", "Science", "Social Studies"]

def add_n_students(students: list) -> None:
    
    """ Ask how many students would be added and add them to the list """
    while True:
        n = input("How many students do you want to enter? ").strip()
        if n.isdigit() and int(n) > 0:
            n = int(n)
            break
        print("Invalid number. Please enter a whole number greater than 0.")
    added = 0
    while added < n:
        print(f"\n--- Student {added + 1} of {n} ---")
        student = create_student(students)
        if student is None:
            print("Try again.")
            continue
        students.append(student)
        added += 1

def is_valid_name(name: str) -> bool:
    """Valid name: non-empty, letters and spaces only."""
    name = name.strip()
    return bool(name) and name.replace(" ", "").isalpha()

def is_valid_section(section: str) -> bool:
    """Valid section: 1-2 digits followed by 1 letter, e.g. 10A, 11B, 9C."""
    section = section.strip().upper()

    if len(section) < 2 or len(section) > 3:
        return False

    number_part = section[:-1]
    letter_part = section[-1]

    return number_part.isdigit() and letter_part.isalpha()

def student_exists(students: list, name: str, section: str) -> bool:
    """Check if a student with the same full name and section already exists."""
    name = name.strip().lower()
    section = section.strip().upper()

    for student in students:
        if student["name"].strip().lower() == name and student["section"].strip().upper() == section:
            return True
    return False

def input_grade(subject: str) -> int:
    """Ask for a grade (0-100) and keep asking until valid."""
    while True:
        value = input(f"Enter {subject} grade (0-100): ").strip()
        if value.isdigit():
            grade = int(value)
            if 0 <= grade <= 100:
                return grade
        print("Invalid grade. Please enter a number between 0 and 100.")

def create_student(students: list) -> dict | None:
    """Create one student dict. Returns None if duplicate."""
    while True:
        name = input("Full name: ").strip()
        if is_valid_name(name):
            break
        print("Invalid name. Use letters and spaces only.")

    while True:
        section = input("Section (e.g. 11B): ").strip().upper()
        if is_valid_section(section):
            break
        print("Invalid section format. Example: 10A, 11B.")

    if student_exists(students, name, section):
        print("Student already exists (same name and section).")
        return None

    grades = {}
    for subject in Subjects:
        grades[subject] = input_grade(subject)

    average = sum(grades.values()) / len(grades)

    return {
        "name": name,
        "section": section,
        "grades": grades,
        "average": average
    }

def overall_class_average(students: list[dict]) -> float:
    total = sum(student["average"] for student in students)
    return total / len(students)

def add_n_students(students: list) -> None:
    """Ask how many students and add them to the list."""
    while True:
        n = input("How many students do you want to enter? ").strip()
        if n.isdigit() and int(n) > 0:
            n = int(n)
            break
        print("Invalid number. Please enter a whole number greater than 0.")

    added = 0
    while added < n:
        print(f"\n--- Student {added + 1} of {n} ---")
        student = create_student(students)
        if student is None:
            print("Try again.")
            continue
        students.append(student)
        added += 1

def get_top_3_students(students: list) -> list:
    """
    Returns a list with up to the top 3 students sorted by highest average.
    Assumes each student dict has key 'average' (float).
    """
    return sorted(students, key=lambda s: s.get("average", 0), reverse=True)[:3]
