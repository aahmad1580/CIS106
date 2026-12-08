class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def calculate_bonus(self, rate):
        return self.salary * rate


class Manager(Employee):
    def long_term_bonus(self):
        return self.calculate_bonus(0.40)


def main():
    employees = [Employee("Ayaan", "Ahmad", 50000), Employee("Jordan", "Lee", 60000)]
    managers = [Manager("Taylor", "Patel", 80000), Manager("Morgan", "Garcia", 100000)]

    print("Employees (10% sample bonus)")
    for employee in employees:
        print(f"{employee.first_name} {employee.last_name} | "
              f"Salary: ${employee.salary:,.2f} | Bonus: ${employee.calculate_bonus(0.10):,.2f}")

    print("\nManagers (40% long-term bonus)")
    for manager in managers:
        print(f"{manager.first_name} {manager.last_name} | "
              f"Salary: ${manager.salary:,.2f} | Long-term bonus: ${manager.long_term_bonus():,.2f}")


if __name__ == "__main__":
    main()
