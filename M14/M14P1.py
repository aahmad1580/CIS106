# Module 14, Problem 1 - Employee bonus

class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def calculate_bonus(self, rate):
        return self.salary * rate


employee = Employee("Ayaan", "Ahmad", 50000)
bonus_percent = float(input("Enter bonus rate as a percent (e.g., 10): "))
bonus = employee.calculate_bonus(bonus_percent / 100)
print(f"Employee: {employee.first_name} {employee.last_name}")
print(f"Salary: ${employee.salary:,.2f}")
print(f"Bonus: ${bonus:,.2f}")
