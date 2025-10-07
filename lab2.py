class Student:
    def __init__(self):
        self.student_id = None
        self.student_name = None
        self.city = None
        self.marks1 = 0
        self.marks2 = 0
        self.marks3 = 0
        self.fee_per_month = 0.0
        self.is_eligible_for_scholarship = False

    # Setter methods
    def set_student_id(self, student_id):
        self.student_id = student_id

    def set_student_name(self, student_name):
        self.student_name = student_name

    def set_city(self, city):
        self.city = city

    def set_marks1(self, marks1):
        self.marks1 = marks1

    def set_marks2(self, marks2):
        self.marks2 = marks2

    def set_marks3(self, marks3):
        self.marks3 = marks3

    def set_fee_per_month(self, fee_per_month):
        self.fee_per_month = fee_per_month

    def set_is_eligible_for_scholarship(self, status):
        self.is_eligible_for_scholarship = status

    # Getter methods
    def get_student_id(self):
        return self.student_id

    def get_student_name(self):
        return self.student_name

    def get_city(self):
        return self.city

    def get_marks1(self):
        return self.marks1

    def get_marks2(self):
        return self.marks2

    def get_marks3(self):
        return self.marks3

    def get_fee_per_month(self):
        return self.fee_per_month

    def get_is_eligible_for_scholarship(self):
        return self.is_eligible_for_scholarship

    # Additional Methods
    def get_annual_fee(self):
        return self.fee_per_month * 12

    def get_total_marks(self):
        return self.marks1 + self.marks2 + self.marks3

    def get_average(self):
        return self.get_total_marks() / 3

    def get_result(self):
        if self.marks1 > 60 and self.marks2 > 60 and self.marks3 > 60:
            return "Pass"
        else:
            return "Fail"


# 🧪 Test Script
s1 = Student()
s1.set_student_id(101)
s1.set_student_name("Aarav")
s1.set_city("Chennai")
s1.set_marks1(85)
s1.set_marks2(78)
s1.set_marks3(90)
s1.set_fee_per_month(2500.0)
s1.set_is_eligible_for_scholarship(True)

s2 = Student()
s2.set_student_id(102)
s2.set_student_name("Bhavna")
s2.set_city("Bangalore")
s2.set_marks1(65)
s2.set_marks2(72)
s2.set_marks3(68)
s2.set_fee_per_month(2200.0)
s2.set_is_eligible_for_scholarship(False)

s3 = Student()
s3.set_student_id(103)
s3.set_student_name("Chirag")
s3.set_city("Hyderabad")
s3.set_marks1(92)
s3.set_marks2(88)
s3.set_marks3(95)
s3.set_fee_per_month(2800.0)
s3.set_is_eligible_for_scholarship(True)

students = [s1, s2, s3]

# 🏆 Student with highest total marks
top_student = max(students, key=lambda s: s.get_total_marks())
print("Highest Total Marks:", top_student.get_student_name())

# 💰 Student with lowest monthly fee
lowest_fee_student = min(students, key=lambda s: s.get_fee_per_month())
print("Lowest Fee Student:", lowest_fee_student.get_student_name(), "-", lowest_fee_student.get_fee_per_month())

print("\n📋 Student Details:")
for s in students:
    print("--------------------------------")
    print("Name:", s.get_student_name())
    print("Total Marks:", s.get_total_marks())
    print("Average:", s.get_average())
    print("Result:", s.get_result())
    print("Scholarship Eligible:", s.get_is_eligible_for_scholarship())
