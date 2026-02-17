# OOP Python: Student Management Assignment

This project implements a `Student` class and demonstrates core Python data structures and operations:
- classes/objects
- lists
- dictionaries
- sets
- tuples
- regex

## File
- `student_management.py` — complete solution for Parts 1–6

## Requirements
- Python 3.10+

## Run
From the project folder:

```powershell
python student_management.py
```

If your environment uses a full executable path, run:

```powershell
C:/msys64/ucrt64/bin/python3.12.exe student_management.py
```

## What the script demonstrates

### Part 1: Class Definition
- `Student` class with:
  - `name` (string)
  - `email` (string)
  - `grades` (list of integers)
- Methods:
  - `add_grade(self, grade)`
  - `average_grade(self)`
  - `display_info(self)`

### Part 2: Working with Objects
- Creates 3 student objects with different initial values
- Adds 2 new grades to each student
- Prints student info and average grade

### Part 3: Dictionary & Set Integration
- Builds `student_dict` mapping email to `Student` object
- Uses `get_student_by_email(email, student_dict)` with `.get()` for safe lookup
- Creates and prints a set of unique grades across all students

### Part 4: Tuple Practice
- `grades_tuple(self)` returns grades as a tuple
- Demonstrates tuple immutability with a `try/except` assignment attempt

### Part 5: List Operations
- Removes last grade with `.pop()`
- Prints first and last grade for each student
- Prints number of grades using `len()`

### Part 6: Bonus
- Validates email format with regex (`name@domain.com` style)
- Counts how many grades are above 90 across all students
