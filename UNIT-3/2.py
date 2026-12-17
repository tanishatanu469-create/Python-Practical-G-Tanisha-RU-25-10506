'''Create a base class Employee with attributes ( emp_id , name , department , base_salary ) and methods
calculate_salary() and display_info() . Derive three subclasses: FullTimeEmployee (adds HRA, DA, bonus), 
PartTimeEmployee (hourly rate × hours worked), and Intern (fixed stipend with attendance factor). Override
methods appropriately, store mixed objects in a list, and generate a polymorphic monthly payroll report 
with total expenditure.'''


# EMPLOYEE PAYROLL MANAGEMENT SYSTEM

# 1. Base Class

class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    # Calculate Salary
    def calculate_salary(self):
        return self.base_salary

    # Display Employee Information
    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary: Rs.", self.calculate_salary())


# 2. Full Time Employee

class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):

        super().__init__(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Override Calculate Salary
    def calculate_salary(self):

        return self.base_salary + self.hra + self.da + self.bonus

    # Override Display Info
    def display_info(self):

        print("\nFULL TIME EMPLOYEE")
        super().display_info()
        print("HRA: Rs.", self.hra)
        print("DA: Rs.", self.da)
        print("Bonus: Rs.", self.bonus)


# 3. Part Time Employee

class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):

        super().__init__(emp_id, name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Override Calculate Salary
    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked

    # Override Display Info
    def display_info(self):

        print("\nPART TIME EMPLOYEE")
        super().display_info()
        print("Hourly Rate: Rs.", self.hourly_rate)
        print("Hours Worked:", self.hours_worked)


# 4. Intern Class

class Intern(Employee):

    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Override Calculate Salary
    def calculate_salary(self):

        return self.stipend * self.attendance_factor

    # Override Display Info
    def display_info(self):

        print("\nINTERN DETAILS")
        super().display_info()
        print("Fixed Stipend: Rs.", self.stipend)
        print("Attendance Factor:", self.attendance_factor)


# ==========================================
# 5. Employee Objects
# ==========================================

employees = []


# Full Time Employee
emp1 = FullTimeEmployee(
    101, "Tanisha", "IT", 30000,
    5000, 3000, 2000
)

# Part Time Employee
emp2 = PartTimeEmployee(
    102, "Rahul", "Support", 200, 80
)

# Intern
emp3 = Intern(
    103, "Priya", "Development", 10000, 0.90
)


# Store mixed objects in a list
employees.append(emp1)
employees.append(emp2)
employees.append(emp3)


# ==========================================
# 6. Monthly Payroll Report
# ==========================================

def generate_payroll_report(employees):

    total_expenditure = 0

    print("\n========================================")
    print("       MONTHLY PAYROLL REPORT")
    print("========================================")

    for emp in employees:

        emp.display_info()

        salary = emp.calculate_salary()

        print("Final Salary: Rs.", round(salary, 2))

        total_expenditure += salary

        print("----------------------------------------")

    print("\nTOTAL EMPLOYEES:", len(employees))

    print("TOTAL MONTHLY EXPENDITURE: Rs.",
          round(total_expenditure, 2))

    print("========================================")


# ==========================================
# 7. Main Program
# ==========================================

generate_payroll_report(employees)
