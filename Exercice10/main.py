## Écrivez votre code ici !
class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def display_details(self):
        print(f"name:{self.name}")
        print(f"age:{self.age}")


class Employee(Person):
    def __init__(self, name, age, salary: int) -> None:
        super().__init__(name, age)
        self.salary = salary

    def display_details(self):
        super().display_details()
        print(f"salary:{self.salary}")


eric = Person("Eric", 64)
jo = Employee("Jonathan", 39, 45000)
eric.display_details()
jo.display_details()
