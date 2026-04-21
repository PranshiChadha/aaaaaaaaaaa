# 1) Parent class
class Person:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def display(self):
        print("Name:", self.name)
        print("ID:", self.id)


# 2) Child class
class Employee(Person):
    def __init__(self, name, id, salary, role):
        super().__init__(name, id)   # calling parent constructor
        self.salary = salary
        self.role = role


# 3) Create object of child class
emp = Employee("Pranshi", 101, 50000, "Developer")


# 4) Call parent class method using child object
emp.display()