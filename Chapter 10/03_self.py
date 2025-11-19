class Employee:
    Language="C"
    salary=500000

    @staticmethod
    def getinfo():
        print(f"The language is {Employee.Language}")

emp1=Employee()
emp1.name="Khushi"
print(emp1.name)
print(emp1.Language)
print(emp1.salary)


emp2=Employee()
emp2.name="Aarav"
print(emp2.name)
print(emp2.Language)
print(emp2.salary)
