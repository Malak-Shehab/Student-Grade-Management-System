# ===== Milestones 1 and 3: Student class =====
class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def get_grades(self):
        return list(self.__grades)

    def add_grades(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            raise ValueError("Grade must be a number between 0 and 100")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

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

    def display_info(self):
        print(f"Student Name: {self.name}, Student ID: {self.student_id}, "
              f"Grades: {self.get_grades()}, "
              f"Average Grade: {self.calculate_average():.2f}, "
              f"Final Grade: {self.calculate_grade()}")


# ===== Milestone 4: Undergraduate and Graduate subclasses =====
class UndergraduateStudent(Student):

    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        super().display_info()
        print(f"Major: {self.major}")


class GraduateStudent(Student):

    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        super().display_info()
        print(f"Program Title: {self.program_title}")


# ===== Milestone 6: Sorting =====
def Grades_sort(students):
    n = len(students)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]
    return students


# ===== Milestone 7: Saving and reading files =====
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
                        s = GraduateStudent(data[1], int(data[2]), data[3])
                    else:
                        s = UndergraduateStudent(data[1], int(data[2]), data[3])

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

# ===== Milestone 9: Teacher menu =====
def find_student(students, student_id):
    for s in students:
        if s.student_id == student_id:
            return s
    return None


def add_student(students):
    name = input("Name: ").strip()
    student_id = input("ID: ").strip()
    if name == "" or student_id == "" or "," in name or "," in student_id:
        print("Name and ID cannot be empty or contain commas.")
        return
    if find_student(students, student_id) is not None:
        print("A student with this ID already exists.")
        return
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


def show_students(students):
    if len(students) == 0:
        print("No students yet.")
        return
    for s in students:
        s.display_info()
        print()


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

if __name__ == "__main__":
    menu()
