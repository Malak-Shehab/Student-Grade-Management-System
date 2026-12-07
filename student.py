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


if __name__ == "__main__":
    undergraduate_student = UndergraduateStudent("Malak", 230, "Electrical and Electronic Engineering")
    graduate_student = GraduateStudent("Lily", 200, "Business Administration")


    undergraduate_student.add_grades(90)
    undergraduate_student.add_grades(80)
    undergraduate_student.add_grades(75)

    graduate_student.add_grades(52)
    graduate_student.add_grades(60)
    graduate_student.add_grades(100)

    undergraduate_student.display_info()
    print()
    graduate_student.display_info()