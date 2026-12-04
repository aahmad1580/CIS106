# Module 13, Problem 1 - Student grades
grades = {"Ahmad": 88, "Lee": 92, "Khan": 79, "Patel": 97}

print(f"{'Student':<16}{'Grade':>8}")
for name, grade in grades.items():
    print(f"{name:<16}{grade:>8.2f}")

class_average = sum(grades.values()) / len(grades)
print(f"{'Class average':<16}{class_average:>8.2f}")
