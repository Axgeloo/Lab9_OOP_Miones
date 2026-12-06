
# Additional Exercise 2: Employee Payroll System

class Employee:

    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):

        regular_hours = min(self.hours_worked, 160)

        overtime_hours = max(self.hours_worked - 160, 0)

        base_salary = regular_hours * self.hourly_rate

        overtime_pay = (
            overtime_hours * self.hourly_rate * 1.5
        )

        total_salary = base_salary + overtime_pay

        return base_salary, overtime_pay, total_salary


employees = []

number = int(input("Enter number of employees: "))

if number < 1:
    print("At least one employee is required.")

else:

    for i in range(number):

        print(f"\nEmployee {i + 1}")

        name = input("Enter employee name: ")

        hourly_rate = float(input("Enter hourly rate: "))

        hours_worked = float(input("Enter hours worked: "))

        if hourly_rate < 0 or hours_worked < 0:
            print("Invalid input. Negative values are not allowed.")
            continue

        employee = Employee(
            name,
            hourly_rate,
            hours_worked
        )

        employees.append(employee)


    print("\n===== EMPLOYEE PAYROLL =====")

    for employee in employees:

        base, overtime, total = employee.calculate_salary()

        print("\nEmployee:", employee.name)

        print("Hours Worked:", employee.hours_worked)

        print(f"Base Salary: P{base:.2f}")

        print(f"Overtime Pay: P{overtime:.2f}")

        print(f"Total Salary: P{total:.2f}")
