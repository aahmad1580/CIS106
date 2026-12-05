# Module 14, Problem 2 - Student tuition

class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.strip().upper()
        self.enrolled_credits = enrolled_credits

    def calculate_tuition(self):
        if self.district_code == "I":
            rate = 250
        else:
            rate = 500
        return self.enrolled_credits * rate


students = [
    Student("Ayaan", "Ahmad", "I", 12),
    Student("Jordan", "Lee", "O", 12),
]
for student in students:
    print(f"{student.first_name} {student.last_name} ({student.district_code}), "
          f"{student.enrolled_credits} credits: ${student.calculate_tuition():,.2f}")
