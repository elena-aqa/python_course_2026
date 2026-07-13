class Employee:
    def __init__(self, name, salary, **kwargs):
        self.name = name
        self.salary = salary
        super().__init__(**kwargs)


class Manager(Employee):
    def __init__(self, department, **kwargs):
        self.department = department
        super().__init__(**kwargs)


class Developer(Employee):
    def __init__(self, programming_language, **kwargs):
        self.programming_language = programming_language
        super().__init__(**kwargs)


class TeamLead(Manager, Developer):
    def __init__(
        self,
        name,
        salary,
        department,
        programming_language,
        team_size,
    ):
        self.team_size = team_size

        super().__init__(
            name=name,
            salary=salary,
            department=department,
            programming_language=programming_language,
        )


def test_team_lead_attributes():
    team_lead = TeamLead(
        name="Helen",
        salary=5000,
        department="QA",
        programming_language="Python",
        team_size=5,
    )

    assert team_lead.name == "Helen"
    assert team_lead.salary == 5000
    assert team_lead.department == "QA"
    assert team_lead.programming_language == "Python"
    assert team_lead.team_size == 5


test_team_lead_attributes()
print("Test passed successfully!")


from abc import ABC, abstractmethod
import math


class Figure(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Figure):

    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    def area(self):
        return self.__width * self.__height

    def perimeter(self):
        return 2 * (self.__width + self.__height)


class Circle(Figure):

    def __init__(self, radius):
        self.__radius = radius

    def area(self):
        return math.pi * self.__radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.__radius


class Triangle(Figure):

    def __init__(self, side_a, side_b, side_c):
        self.__side_a = side_a
        self.__side_b = side_b
        self.__side_c = side_c

    def perimeter(self):
        return self.__side_a + self.__side_b + self.__side_c

    def area(self):
        p = self.perimeter() / 2
        return math.sqrt(
            p
            * (p - self.__side_a)
            * (p - self.__side_b)
            * (p - self.__side_c)
        )


figures = [
    Rectangle(10, 5),
    Circle(7),
    Triangle(3, 4, 5)
]

for figure in figures:
    print(f"{figure.__class__.__name__}:")
    print(f"Площа: {figure.area():.2f}")
    print(f"Периметр: {figure.perimeter():.2f}")
    print()