import re


class Student:
    def __init__(self, name: str, email: str, grades: list[int]):
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade: int) -> None:
        self.grades.append(grade)

    def average_grade(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def display_info(self) -> None:
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    def grades_tuple(self) -> tuple[int, ...]:
        return tuple(self.grades)


def get_student_by_email(email: str, student_dict: dict[str, Student]) -> Student | None:
    return student_dict.get(email)


def is_valid_email(email: str) -> bool:
    # Matches simple name@domain.com format
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.com$"
    return bool(re.match(pattern, email))


def main() -> None:
    # Part 2: Create 3 student objects with initial data
    students = [
        Student("Alice Johnson", "alice.johnson@example.com", [88, 92, 79]),
        Student("Brandon Lee", "brandon.lee@example.com", [95, 84, 90]),
        Student("Carmen Diaz", "carmen.diaz@example.com", [73, 89, 94]),
    ]

    # Add 2 new grades to each student
    new_grades = {
        "alice.johnson@example.com": [91, 85],
        "brandon.lee@example.com": [97, 88],
        "carmen.diaz@example.com": [100, 87],
    }

    for student in students:
        for grade in new_grades[student.email]:
            student.add_grade(grade)

    print("=== Student Info + Average (after adding grades) ===")
    for student in students:
        student.display_info()
        print(f"Average Grade: {student.average_grade():.2f}")
        print("-" * 40)

    # Part 3: Dictionary & Set Integration
    student_dict = {student.email: student for student in students}

    print("\n=== Safe dictionary lookup with .get() ===")
    lookup_email = "brandon.lee@example.com"
    found_student = get_student_by_email(lookup_email, student_dict)
    if found_student:
        print(f"Found student: {found_student.name} ({lookup_email})")
    else:
        print(f"No student found for {lookup_email}")

    unique_grades = {grade for student in students for grade in student.grades}
    print(f"Unique grades across all students: {unique_grades}")

    # Part 4: Tuple Practice
    print("\n=== Tuple immutability demo ===")
    for student in students:
        grades_as_tuple = student.grades_tuple()
        print(f"{student.name} tuple: {grades_as_tuple}")
        try:
            grades_as_tuple[0] = 999
        except TypeError as error:
            print(f"Cannot modify tuple for {student.name}: {error}")

    # Part 5: List Operations
    print("\n=== List operations ===")
    for student in students:
        removed = student.grades.pop()
        first_grade = student.grades[0] if student.grades else None
        last_grade = student.grades[-1] if student.grades else None

        print(f"{student.name}: removed last grade {removed}")
        print(f"First grade: {first_grade}, Last grade: {last_grade}")
        print(f"Number of grades: {len(student.grades)}")
        print("-" * 40)

    # Part 6: Bonus (Optional)
    print("\n=== Bonus: Email validation & grades above 90 ===")
    for student in students:
        status = "valid" if is_valid_email(student.email) else "invalid"
        print(f"{student.email} is {status}")

    grades_above_90_count = sum(1 for student in students for grade in student.grades if grade > 90)
    print(f"Count of grades above 90: {grades_above_90_count}")


if __name__ == "__main__":
    main()
