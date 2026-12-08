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

def Grades_sort(students):
    n = len(students)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]
    return students


if __name__ == "__main__":
    s1 = UndergraduateStudent("Ali", 100500, "Mechanical")
    s2 = GraduateStudent("Lia", 100501, "Physiotherapy")
    s3 = UndergraduateStudent("Alia", 101000, "CS")

    s1.add_grades(70)
    s1.add_grades(75)
    s1.add_grades(80)

    s2.add_grades(90)
    s2.add_grades(95)
    s2.add_grades(85)

    s3.add_grades(60)
    s3.add_grades(65)
    s3.add_grades(70)
   
    students = [s1, s2, s3]
    sorted_students = Grades_sort(students)

    print("Students sorted by average grade (lowest to highest):\n")
    for s in sorted_students:
        s.display_info()
        print()
