# Student Grade Management System

This is a Python project that helps teachers manage student grades. The teacher can add undergraduate and graduate students, enter their grades, and the program calculates each student's average and letter grade, sorts the students, and saves the records to a file. 

## System Description

The system is a menu-driven Python program for teachers. A teacher can add a student (undergraduate or graduate), enter grades, view all students, sort them by average grade, and save or retrieve records using a text file.

Grades must be numbers from 0 to 100. Anything else is rejected. A student with no grades gets an average of 0 and a letter grade of "N/A" instead of crashing the program. If the saved file is missing, the program shows a message and continues, preventing it from crashing.

The project follows object-oriented design: a `Student` base class with `UndergraduateStudent` and `GraduateStudent` subclasses inheriting from the base class.

## Code Breakdown

### The Student class (Milestones 1 and 3)

```python
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []
```
Creates the class Student with the attributes: name and student_id 

```python
self.__grades = []
```
The two underscores make the grades private, so other code can't change them directly. The only way to add grades is by using `add_grades` and the only way to read them is `get_grades`.

```python
def get_grades(self):
    return list(self.__grades)
```
This returns a copy of the list, not the list itself, so nobody outside the class can edit the real grades by accident. So any edits would be on the copy and the original list is left unaltered.

```python
def add_grades(self, grade):
    if isinstance(grade, (int, float)) and 0 <= grade <= 100:
        self.__grades.append(grade)
    else:
        raise ValueError("Grade must be a number between 0 and 100")
```
This checks that the grade the teacher input is a number from 0 to 100( 0 and 100 are included). If it is, the grade is added. If not, the program raises an error, so an invalid grade is rejected instead of being stored.

```python
def calculate_average(self):
    if len(self.__grades) == 0:
        return 0
    return sum(self.__grades) / len(self.__grades)
```
The average is the sum divided by the number of grades (if the number of grades is 0, when dividing by zero the system would crash). So the first two lines are to handle a student with no grades, so the program doesn't crash. If the student has a grade it proceeds by adding the grades(finding the sum) and dividing by the length of the grades(how many grades were entered).

```python
def calculate_grade(self):
    if len(self.__grades) == 0:
        return "N/A"
    average = self.calculate_average()
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
```
The first line checks if there are grades if not it returns "N/A". If there are grades provided it turns the average of the grades into a letter: A for 90 and above, B for 80 and above, C for 70 and above, D for 60 and above, and F below that. 

```python
def display_info(self):
    print(f"Student Name: {self.name}, Student ID: {self.student_id}, "
          f"Grades: {self.get_grades()}, "
          f"Average Grade: {self.calculate_average():.2f}, "
          f"Final Grade: {self.calculate_grade()}")
```
This is just to print all the information given and calculated: name, Student ID, Average Grade, and Final Grade

### The subclasses (Milestone 4)

```python
class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major
```
`UndergraduateStudent` inherits from `Student`, so it gets all the same attributes and methods. `super().__init__` is for the attributes of the base class `Student`, to be passed to the subclass `UndergraduateStudent` and then this class adds its own attribute, `major`.(`super().__init__` just gets all the attributes from base class to subclass)

```python
def display_info(self):
    super().display_info()
    print(f"Major: {self.major}")
```
This overrides `display_info`. It first runs the base class `Student` version, then prints the major on a new line. 

```python 
class GraduateStudent(Student):

    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        super().display_info()
        print(f"Program Title: {self.program_title}")
```
`GraduateStudent` works the same way as `UndergraduateStudent`, but with `program_title` instead of `major`.


### Sorting (Milestone 6)

```python
def Grades_sort(students):
    n = len(students)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]
    return students
```
This is a bubble sort. It compares each student's grades with the one next to them and swaps them if the left one has a higher average. Each pass pushes the highest average to the end (right), so after enough passes the list is sorted from lowest to highest. The grade we are standing on is being compared to the one to its right, if the left has a higher average (the one we were standing on) it gets swapped (making the smaller on the left and larger on the right) it keeps getting repeated until eventually the highest or largest is on the right and the smallest is on the left.

### File handling (Milestone 7)

```python
def save_students(students, filename="students.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for s in students:
            if isinstance(s, GraduateStudent):
                student_type = "Graduate"
                study = s.program_title
            else:
                student_type = "Undergraduate"
                study = s.major
            grades = ";".join(str(g) for g in s.get_grades())
            f.write(f"{student_type},{s.name},{s.student_id},{study},{grades}\n")
```
This function saves the students to a file named `students.txt`.
`with open(...)` opens the file and closes the file automatically, even if an error occurs. `"w"` is write mode so it replaces the old and creates a file if the file does not exist. The `\n` puts each student on a new line. ` as f` gives the open file the nickname f (as if it is stored in the variable f)

```python 
 for s in students:
            if isinstance(s, GraduateStudent):
                student_type = "Graduate"
                study = s.program_title
            else:
                student_type = "Undergraduate"
                study = s.major
            grades = ";".join(str(g) for g in s.get_grades())
            f.write(f"{student_type},{s.name},{s.student_id},{study},{grades}\n")
```
`for s in students:` starts the loop and `s` is the current student.

`if isinstance(s, GraduateStudent):` this just checks if the student(s) is a graduate student. As graduate has program title for the study while undergraduate student has major. 

`grades = ";".join(str(g)` changes the grades from number into text and separates them using semicolons.

`f.write(f"{student_type},{s.name},{s.student_id},{study},{grades}\n")` This writes one line to the file with the five values separated by commas. \n ends the line, so the next student starts on a new line. 


```python
def read_students(filename="students.txt"):
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    data = line.split(",")
                    if data[0] == "Graduate":
                        s = GraduateStudent(data[1], data[2], data[3])
                    else:
                        s = UndergraduateStudent(data[1], data[2], data[3])

                    for g in data[4].split(";"):
                        if g:
                            grade = float(g)
                            if grade.is_integer():
                                grade = int(grade)
                            s.add_grades(grade)
                    students.append(s)
                except (IndexError, ValueError):
                    print(f"Skipping bad line {line_number}: {line}")
    except FileNotFoundError:
        print(f"File '{filename}' was not found.")
    return students
```
`for line_number, line in enumerate(f, start=1):` goes through the file one line at a time. `enumerate` also counts the lines (starting at 1), so a warning can say which line is bad.

`line = line.strip()` removes the `\n` and any spaces at the end of the line. `if not line: continue` skips blank lines to prevent system from crashing.

`data = line.split(",")` cuts the line into a list of fields. For `Graduate,Lia,100501,Physiotherapy,90;95;85`, `data[0]` is the type, `data[1]` the name, `data[2]` the ID, `data[3]` the major or program, and `data[4]` the grades.

`if data[0] == "Graduate":` The type (undergraduate or graduate) is saved at the start of every line to decide which class to create. 

`for g in data[4].split(";"):` cuts the grades text into separate grades. Each one is turned into a number with `float(g)`, and `is_integer()` changes `90.0` back to `90`. 

`s.add_grades(grade)` adds it through the normal validation, so a bad grade in the file is rejected too.

`students.append(s)` adds the new student to the list.

`try/except (IndexError, ValueError)` catches a badly formatted line, such as missing fields or an invalid grade. The program prints a warning, skips that line and carries on instead of crashing.

`except FileNotFoundError:` runs if the file doesn't exist. It prints a message, and `return students` then returns an empty list, so the program doesn't crash.

### Testing (Milestone 8)

```python
from student import *
import unittest

class testClass(unittest.TestCase):
```
`from student import *` brings in everything from `student.py` (the classes and the `save_students` and `read_students` functions) so the tests can use them. 
`import unittest` loads Python's built-in testing tool. 
`class testClass(unittest.TestCase):` creates a test class. Every method inside it that starts with `test_` is run automatically as one test.

```python
    def test_valid_average(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        s.add_grades(90)
        s.add_grades(80)
        s.add_grades(70)
        self.assertEqual(s.calculate_average(),80)
```
This checks that a student with valid grades gets the correct average. It creates a student, adds the grades 90, 80 and 70, and `assertEqual` checks that `calculate_average()` returns 80 (240 divided by 3). If it returns anything else, the test fails.

```python
    def test_invalid_grades(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        with self.assertRaises(ValueError):
            s.add_grades(-1)
        with self.assertRaises(ValueError):
            s.add_grades(101)
        with self.assertRaises(ValueError):
            s.add_grades("abc")
```
This checks that invalid grades are rejected. `with self.assertRaises(ValueError):` means the test passes only if the code inside raises a `ValueError`. It is tried three times: `-1` (below 0), `101` (above 100) and `"abc"` (not a number). If `add_grades` accepted any of them, no error would be raised and the test would fail.

```python
    def test_no_grades(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        self.assertEqual(s.calculate_average(),0)
        self.assertEqual(s.calculate_grade(),"N/A")
```
This checks that a student with no grades is handled correctly. No grades are added, so the average must be 0 and the letter grade must be `"N/A"`. This proves the program does not crash from dividing by zero.

```python
    def test_read_students(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        s.add_grades(90)
        s.add_grades(80)
        s.add_grades(70)
        save_students([s],"test_students.txt")
        students=read_students("test_students.txt")
        self.assertEqual(len(students),1)
        self.assertEqual(students[0].get_grades(),[90,80,70])
```
This checks that a file containing student information is read correctly. It creates a student with three grades and saves it to a separate file, `test_students.txt`, so the real `students.txt` is not touched. Then `read_students` reads the file back. The first `assertEqual` checks that exactly one student was read, and the second checks that the grades came back as `[90, 80, 70]`.

```python
    def test_missing_file(self):
        students= read_students("missing.txt")
        self.assertEqual(students,[])
```
This checks that a missing file does not crash the program. `missing.txt` does not exist, so `read_students` catches the `FileNotFoundError` and returns an empty list. 
`assertEqual` checks that the result is `[]`.

```python
if __name__ == "__main__":
    unittest.main()
```
This runs all the tests when the file is run directly. With `py -m unittest -v`, the tests are found and run automatically.


### Teacher menu (Milestone 9)

```python
def find_student(students, student_id):
    for s in students:
        if s.student_id == student_id:
            return s
    return None
```
This is a function that looks for a student by ID. `for s in students:` goes through the list one student at a time, and `s` is the current student. If `s.student_id` matches the ID that was given, the student is returned. If the loop finishes without a match(goes through al the list without finding the match), the function returns `None`. It is used when adding a student (to stop duplicate IDs), when entering grades, and when retrieving records.

```python
def add_student(students):
    name = input("Name: ").strip()
    student_id = input("ID: ").strip()
    if name == "" or student_id == "" or "," in name or "," in student_id:
        print("Name and ID cannot be empty or contain commas.")
        return
```
`input()` asks the teacher to type the name and ID, and `.strip()` removes extra spaces at the start and end. The `if` rejects an empty name or ID, and any comma. Commas are not allowed because `save_students` separates the fields with commas. `return` ends the function early so nothing is added.

```python
    if find_student(students, student_id) is not None:
        print("A student with this ID already exists.")
        return
```
This uses `find_student` to check the ID. If a student is found (not `None`), the program prints a message and stops, so two students can never have the same ID.

```python
    kind = input("Type 1 for Undergraduate or 2 for Graduate: ").strip()
    if kind == "1":
        major = input("Major: ").strip().replace(",", " ")
        students.append(UndergraduateStudent(name, student_id, major))
        print("Student added.")
    elif kind == "2":
        program = input("Program title: ").strip().replace(",", " ")
        students.append(GraduateStudent(name, student_id, program))
        print("Student added.")
    else:
        print("Invalid type.")
```
The teacher chooses the student type. If they type `1`, the program asks for the major and creates an `UndergraduateStudent`. If they type `2`, it asks for the program title and creates a `GraduateStudent`. `.replace(",", " ")` changes any comma into a space, to protect the file format. `students.append(...)` adds the new object to the list. Any other input prints "Invalid type." and no student is created.

```python
def enter_grades(students):
    student = find_student(students, input("Student ID: ").strip())
    if student is None:
        print("Student not found.")
        return
    print("Type a grade from 0 to 100. Press Enter on an empty line to finish.")
    while True:
        text = input("Grade: ").strip()
        if text == "":
            break
        try:
            grade = float(text)
            if grade.is_integer():
                grade = int(grade)
            student.add_grades(grade)
            print("Grade added.")
        except ValueError:
            print("Invalid grade. Enter a number between 0 and 100.")
```
The teacher types a student ID and `find_student` looks for that student. If it returns `None`, the program prints a message and stops instead of crashing.

`while True:` keeps asking for grades, so the teacher can enter as many as they want. Pressing Enter on an empty line gives `text == ""`, and `break` ends the loop.

`float(text)` turns the typed text into a number, and `is_integer()` changes `90.0` back to `90`. 
`student.add_grades(grade)` adds it through the validation from Milestone 3. 
`except ValueError:` catches both text that is not a number (like `abc`) and numbers outside 0 to 100, so the program prints an error and asks again instead of crashing.

```python
def show_students(students):
    if len(students) == 0:
        print("No students yet.")
        return
    for s in students:
        s.display_info()
        print()
```
If the list is empty, it prints "No students yet." and stops. Otherwise it calls `display_info()` on every student. Because `display_info` is overridden in the subclasses (Milestone 4), undergraduates show their major and graduates show their program title, using the same line of code.

```python
def menu():
    students = []
    while True:
        print("\n===== Student Grade Management =====")
        print("1. Add a student")
        print("2. Enter grades")
        print("3. Show all students")
        print("4. Sort students by average grade")
        print("5. Save records")
        print("6. Retrieve records")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
```
`students = []` is the list that holds all the student objects while the program runs.
 `while True:` keeps showing the menu until the teacher chooses to exit.`choice` stores the option they typed.

```python
        if choice == "1":
            add_student(students)
        elif choice == "2":
            enter_grades(students)
        elif choice == "3":
            show_students(students)
        elif choice == "4":
            Grades_sort(students)
            show_students(students)
        elif choice == "5":
            save_students(students)
            print("Records saved to students.txt.")
```
Each option calls the function that does that job. Option 4 sorts the list with `Grades_sort` (Milestone 6) and then shows it. Option 5 calls `save_students` (Milestone 7) to write the records to `students.txt`.

```python
        elif choice == "6":
            loaded = read_students()
            added = 0
            for s in loaded:
                if find_student(students, s.student_id) is None:
                    students.append(s)
                    added += 1
            print(f"Read {len(loaded)} record(s) from the file, {added} new student(s) added.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from the menu.")
```
Option 6 calls `read_students` (Milestone 7) and stores the result in `loaded`. Each student is added only if their ID is not already in the list, so retrieving twice does not create duplicates.
 `added` counts the new students, and the message tells the teacher how many were read and how many were new.
  Option 0 prints a goodbye message and `break` ends the loop. Any other input prints a message and the menu is shown again.

```python
if __name__ == "__main__":
    menu()
```
This starts the menu only when the file is run directly. When the unit tests import the file, the menu does not start.

## Objectives

- Design a `Student` base class with `UndergraduateStudent` and `GraduateStudent` subclasses (object-oriented programming).
- Keep grades private and validate that every grade is between 0 and 100.
- Calculate each student's average and letter grade, and sort students by average.
- Save and retrieve records using a text file, and handle a missing file safely.
- Test the system with unit tests and use Git and GitHub for version control.
- Deploy the program on a Raspberry Pi so a teacher can use it easily.(in this case a simulator was used)

## Features

- Add undergraduate and graduate students
- Enter grades (invalid grades are rejected)
- Automatic average and letter grade
- Sort students by average grade (ascending)
- Save and retrieve records from `students.txt`
- Safe handling of empty grade lists, bad lines and missing files
- Simple numbered menu for the teacher

## Requirements

- Python 3 
- Git 
- Tested on Windows (VS Code) and Linux-Lab

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Malak-Shehab/Student-Grade-Management-System.git
cd Student-Grade-Management-System
```

2. Check that Python is installed:

```bash
python3 --version
```

Nothing else needs to be installed.

## Usage

1. Open the project folder in VS Code .
2. Run the program:

```bash
py student.py
```

On Linux, use `python3 Student.py`.

| Option | Action |
|---|---|
| 1 | Add a student |
| 2 | Enter grades (press Enter on an empty line to finish) |
| 3 | Show all students |
| 4 | Sort students by average grade |
| 5 | Save records to `students.txt` |
| 6 | Retrieve records (adds saved students, skips IDs already in memory) |
| 0 | Exit |

## Testing

The tests use Python's `unittest`. Run them with:

```bash
py -m unittest -v
```

| Test | What it checks |
|---|---|
| `test_valid_average` | Grades 90, 80, 70 give an average of 80 |
| `test_invalid_grades` | -1, 101 and "abc" are rejected |
| `test_no_grades` | No grades gives an average of 0 and "N/A" |
| `test_read_students` | A saved file is read back correctly |
| `test_missing_file` | A missing file returns an empty list and does not crash |

All 5 tests pass.

![Test results](screenshots/tests.png)



## Repository Structure

```
Student-Grade-Management-System/
├── student.py          # Student classes, sorting, file handling and menu
├── test_student.py     # Unit tests (unittest)
├── students.txt        # Saved records (created when you choose option 5)
├── screenshots/        # Test results and Raspberry Pi screenshots
└── README.md           # Documentation
```
## Deployment (Raspberry Pi simulation)

The program was deployed in a simulated Raspberry Pi Linux terminal environment (Linux-Lab, LabEx). It was not run on physical Raspberry Pi hardware. The program uses only the Python standard library, so the same steps apply on a real Raspberry Pi running Raspberry Pi OS.

1. Open a terminal in the Linux-Lab and go to the home folder:

```bash
cd
```

2. Create a folder for the programs and move into it:

```bash
mkdir programming
cd programming
```

3. Create a folder for this milestone and move into it:

```bash
mkdir milestone9
cd milestone9
```

4. Check that you are in the right folder:

```bash
pwd
```

The output is `/home/labex/programming/milestone9`.

5. Create the program file with nano and paste the code in:

```bash
nano Student.py
(the file was saved as Student.py in the lab; in the repository it is student.py)
```

6. Save (`Ctrl+O`, then `Enter`) and exit nano (`Ctrl+X`).
7. Run the program:

```bash
python3 Student.py
```

The menu appears and the teacher can add students, enter grades, save and retrieve records. The unit tests were run separately in VS Code (see the Testing section).

![Running in the Raspberry Pi simulation](screenshots/Deployment_menu.png)