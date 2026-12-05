# Module 14, Problem 3 - Student tuition with a dictionary

class Student:
    tuition_rates = {"I": 250, "O": 500, "X": 800, "G": 250}

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.strip().upper()
        self.enrolled_credits = enrolled_credits

    def calculate_tuition(self):
        rate = self.tuition_rates.get(self.district_code, self.tuition_rates["O"])
        return self.enrolled_credits * rate


students = [
    Student("Ayaan", "Ahmad", "I", 12),
    Student("Jordan", "Lee", "O", 12),
    Student("Taylor", "Patel", "X", 12),
    Student("Morgan", "Garcia", "G", 12),
]
for student in students:
    print(f"{student.first_name} {student.last_name} ({student.district_code}), "
          f"{student.enrolled_credits} credits: ${student.calculate_tuition():,.2f}")
