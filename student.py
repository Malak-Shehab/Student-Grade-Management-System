# ===== Milestones 1 and 3: Student base class =====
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


# ===== Milestone 5 to 7 demo =====
if __name__ == "__main__":
    s1 = UndergraduateStudent("Ali", "100500", "Mechanical")
    s2 = GraduateStudent("Lia", "100501", "Physiotherapy")
    s3 = UndergraduateStudent("Alia", "101000", "CS")

    s1.add_grades(70)
    s1.add_grades(75)
    s1.add_grades(80)

    s2.add_grades(90)
    s2.add_grades(95)
    s2.add_grades(85)

    s3.add_grades(60)
    s3.add_grades(65)
    s3.add_grades(70)

    sorted_students = Grades_sort([s1, s2, s3])

    save_students(sorted_students)
    print("Students saved to students.txt\n")

    loaded = read_students()
    print("Students read back from the file:\n")
    for s in loaded:
        s.display_info()
        print()

    print("Trying a file that does not exist:")
    missing = read_students("missing.txt")
    print(f"Students found: {len(missing)}")