class Car:

    def __init__(self, model, price):
        self.model = model
        self.price = price

    def get_info(self):  # first param should be self
        return f"The car Model is {self.model} and the price is {self.price}"


car1 = Car("tesla", 12.4)

print(car1.get_info())


# another way - modern python

from dataclasses import dataclass


@dataclass
class Bus:
    model: str
    price: float


bus1 = Bus("volvo", 234.99)
print(bus1)

# the above class delaration is short hand for . note the dunder-methods
# class Car:
#     def __init__(self, model: str, price: float):
#         self.model = model
#         self.price = price

#     def __repr__(self):
#         return f"Car(model={self.model}, price={self.price})"

# #also PYTHON DOES NOT ENFORCE PRIVATE OR PROTECTED ACCESS SPECIFIER- WE ARE ALL ADULT PHIOSOPHY
# Public	public	default
# Protected	protected	_name (convention)
# Private	private	__name (name mangling, not strict)

# INHERITANCE


class SportsCar(Car):
    def get_max_speed(self):
        return 200


sc1 = SportsCar("ferrari", 3334.55)
print(sc1.get_info())
print(sc1.get_max_speed())


# another example - adding additional instnace attribute in child class 


class Employee:

    def __init__(self, name, salary):
        self.emp_name = name
        self.salary = salary

    def __str__(self):
        return f"Employee Name is {self.emp_name} and his/her salary is {self.salary}"


e1 = Employee("alice", 234)
print(e1)


class Manager(Employee):
    def __init__(self, name, salary, number_of_reports):
        super().__init__(name, salary)
        self.number_of_reports = number_of_reports

    def __str__(self):
        return (
            f"Manager name={self.emp_name},"
            f"salary={self.salary},"
            f"rpoerts={self.number_of_reports}"
        )


m1 = Manager("Bob", 333, 4)
print(m1)


#NEXT TODO POLYMORPHIC