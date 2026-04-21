class Company:
    def __init__(self, name, address, phone):
        self.name = name
        self.address = address
        self.phone = phone
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee):
        self.employees.remove(employee)

    def get_employees(self):
        return self.employees

    def get_employee(self, employee_id):
        for employee in self.employees:
            if employee.id == employee_id:
                return employee
        return None

class Employee:
    def __init__(self, id, name, position, salary):
        self.id = id
        self.name = name
        self.position = position
        self.salary = salary

class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee):
        self.employees.remove(employee)

class Project:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee):
        self.employees.remove(employee)

class Salary:
    def __init__(self, amount, payment_date):
        self.amount = amount
        self.payment_date = payment_date

class Tax:
    def __init__(self, amount, payment_date):
        self.amount = amount
        self.payment_date = payment_date

def main():
    company = Company("ABC Corporation", "123 Main St", "555-555-5555")
    employee1 = Employee(1, "John Doe", "Manager", 50000)
    employee2 = Employee(2, "Jane Smith", "Developer", 40000)
    company.add_employee(employee1)
    company.add_employee(employee2)
    department = Department("IT")
    department.add_employee(employee1)
    department.add_employee(employee2)
    project = Project("New Project", 100000)
    project.add_employee(employee1)
    project.add_employee(employee2)
    salary = Salary(50000, "2022-01-01")
    tax = Tax(10000, "2022-01-01")
    print(company.name)
    print(company.address)
    print(company.phone)
    print([employee.name for employee in company.employees])
    print(department.name)
    print([employee.name for employee in department.employees])
    print(project.name)
    print(project.budget)
    print([employee.name for employee in project.employees])
    print(salary.amount)
    print(salary.payment_date)
    print(tax.amount)
    print(tax.payment_date)

if __name__ == "__main__":
    main()