# Module 13, Problem 2 - Student and class averages
def calculate_class_averages(student_grades):
    grade_totals = [0, 0, 0]
    for scores in student_grades.values():
        for index in range(3):
            grade_totals[index] += scores[index]

    class_averages = []
    for total in grade_totals:
        class_averages.append(total / len(student_grades))
    return class_averages


grades = {
    "Ahmad": [88, 92, 90],
    "Lee": [92, 94, 96],
    "Khan": [79, 81, 83],
    "Patel": [97, 95, 93],
}

print(f"{'Student':<16}{'Average':>8}")
for name, scores in grades.items():
    average = sum(scores) / len(scores)
    print(f"{name:<16}{average:>8.2f}")

print("\nClass averages by grade")
for number, average in enumerate(calculate_class_averages(grades), start=1):
    print(f"Grade {number}: {average:.2f}")
