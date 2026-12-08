import os
os.system("cls")
from abc import ABC, abstractmethod


class Employee(ABC):
    """Barcha xodimlar uchun abstrakt ota klass."""

    def __init__(self, name: str, salary: float):
        if not name.strip():
            raise ValueError("Xodim ismi bo'sh bo'lmasligi kerak.")
        if salary < 0:
            raise ValueError("Maosh manfiy bo'lishi mumkin emas.")
        self.name = name
        self.salary = float(salary)

    @abstractmethod
    def get_details(self) -> str:
        pass

    @abstractmethod
    def calculate_bonus(self) -> float:
        pass


class Manager(Employee):
    """Manager 10 foiz bonus oladi."""

    def __init__(self, name: str, salary: float, department: str):
        super().__init__(name, salary)
        self.department = department

    def get_details(self) -> str:
        return (
            f"Manager: {self.name}, Department: {self.department}, "
            f"Salary: {self.salary:.0f}"
        )

    def calculate_bonus(self) -> float:
        return self.salary * 0.10


class Developer(Employee):
    """Developer 5 foiz bonus oladi."""

    def __init__(self, name: str, salary: float, programming_language: str):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def get_details(self) -> str:
        return (
            f"Developer: {self.name}, "
            f"Programming Language: {self.programming_language}, "
            f"Salary: {self.salary:.0f}"
        )

    def calculate_bonus(self) -> float:
        return self.salary * 0.05


if __name__ == "__main__":
    employees = [
        Manager("Alice", 120000, "Sales"),
        Developer("Bob", 100000, "Python")
    ]

    # Polymorphism: bir xil metod turli klasslarda turlicha ishlaydi.
    for employee in employees:
        print(employee.get_details())
        print(f"Bonus: {employee.calculate_bonus():.0f} so'm")
        print("-" * 40)
