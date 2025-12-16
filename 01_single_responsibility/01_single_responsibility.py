"""
1. S - Single Responsibility Principle (SRP)

The Rule: Each class should have only ONE job or reason to change.
A class should have only one reason to change
A class should do only one thing
"""



print("1. SINGLE RESPONSIBILITY PRINCIPLE (SRP)")


# ❌ BAD EXAMPLE - One class doing too many things


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def calculate_salary(self):
        """Calculates salary - This IS Employee's job ✓"""
        return self.salary * 12
    
    def save_to_database(self):
        """Saving to database - NOT Employee's job ✗"""
        print(f"Saving {self.name} to database...")
    
    def generate_report(self):
        """Generating reports - NOT Employee's job ✗"""
        print(f"Report for {self.name}: Annual Salary = ${self.calculate_salary()}")
    
    def send_email(self):
        """Sending emails - NOT Employee's job ✗"""
        print(f"Sending email to {self.name}...")

# Using bad example
bad_emp = Employee("John", 5000)
bad_emp.calculate_salary()
bad_emp.save_to_database()
bad_emp.generate_report()
bad_emp.send_email()

# "- Employee class has 4 different responsibilities"
# "- If email system changes, we modify Employee class"
# "- If database changes, we modify Employee class"
# "- Hard to test and maintain"

# ✅ GOOD EXAMPLE - Each class has ONE responsibility

class Employee:
    """Only handles employee data - ONE job"""
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def calculate_salary(self):
        return self.salary * 12

class EmployeeDatabase:
    """Only handles database operations - ONE job"""
    def save(self, employee: Employee):
        print(f"✓ Saving {employee.name} to database...")

class EmployeeReportGenerator:
    """Only handles report generation - ONE job"""
    def generate(self, employee):
        print(f"✓ Report for {employee.name}: Annual = ${employee.calculate_salary()}")

class EmailService:
    """Only handles email sending - ONE job"""
    def send_email(self, employee):
        print(f"✓ Email sent to {employee.name}")

# Using good example
good_emp = Employee("Raju", 6000)
db = EmployeeDatabase()
report = EmployeeReportGenerator()
email = EmailService()

db.save(good_emp)
report.generate(good_emp)
email.send_email(good_emp)


# "- Each class has ONE clear responsibility"
# "- Email changes? Only modify EmailService"
# "- Database changes? Only modify EmployeeDatabase"
# "- Easy to test each component separately"
