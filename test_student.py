from student import *
import unittest

class testClass(unittest.TestCase):
    def test_valid_average(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        s.add_grades(90)
        s.add_grades(80)
        s.add_grades(70)
        self.assertEqual(s.calculate_average(),80)

    def test_invalid_grades(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        with self.assertRaises(ValueError):
            s.add_grades(-1)
        with self.assertRaises(ValueError):
            s.add_grades(101)
        with self.assertRaises(ValueError):
            s.add_grades("abc")
    
    def test_no_grades(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        self.assertEqual(s.calculate_average(),0)
        self.assertEqual(s.calculate_grade(),"N/A")

    def test_read_students(self):
        s=UndergraduateStudent("Ali", 101, "EEE")
        s.add_grades(90)
        s.add_grades(80)
        s.add_grades(70)
        save_students([s],"test_students.txt")
        students=read_students("test_students.txt")
        self.assertEqual(len(students),1)
        self.assertEqual(students[0].get_grades(),[90,80,70])

    def test_missing_file(self):
        students= read_students("missing.txt")
        self.assertEqual(students,[])

if __name__ == "__main__":
    unittest.main()