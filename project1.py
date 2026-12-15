class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def calculate_grade(self):
        if self.marks < 0 or self.marks > 100:
            raise ValueError("Invalid marks! Marks must be between 0 and 100.")
        if self.marks >= 85:
            return "A"
        elif self.marks >= 65:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "Needs Improvement"

    def display_result(self):
        try:
            grade = self.calculate_grade()
            print("Name:", self.name)
            print("Marks:", self.marks)
            print("Grade:", grade)
            print("*******************")

        except ValueError as e:
            print("Name:", self.name)
            print("Error:", e)
            print("*******************")

students = [
    Student("Joyce", 95),
    Student("Senthu", 82),
    Student("Sara", 65),
    Student("Murugalakshmi", 40),
    Student("Mahalakshmi", 105)
]

print("STUDENT RESULTS")
print("*********************")

for student in students:
    student.display_result() 
