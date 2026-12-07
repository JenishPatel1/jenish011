
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)



class Employee(Person):
    
    def __init__(self, name="Unknown", age=0, emp_id="N/A", salary=0.0):
        super().__init__(name, age)   
        self.__emp_id = emp_id        
        self.__salary = float(salary) # Private variable (Encapsulation)

    
    def get_emp_id(self):
        return self.__emp_id

    def set_emp_id(self, new_id):
        self.__emp_id = new_id

 
    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary >= 0:
            self.__salary = float(new_salary)
        else:
            print("Salary cannot be negative.")

    
    def display(self):
        super().display()
        print("Employee ID:", self.__emp_id)
        print("Salary: $", self.__salary, sep="")

    
    def __del__(self):
        pass



class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

   
    def display(self):
        super().display()
        print("Department:", self.department)



class Developer(Employee):
    def __init__(self, name, age, emp_id, salary, language):
        super().__init__(name, age, emp_id, salary)
        self.language = language

    
    def display(self):
        super().display()
        print("Programming Language:", self.language)



is_manager_sub = issubclass(Manager, Employee)
is_dev_sub = issubclass(Developer, Employee)



print("--- Python OOP Project: Employee Management System ---")

person = None
employee = None
manager = None

while True:
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        person = Person(name, age)
        print("\nPerson created with name:", name, "and age:", age)

    elif choice == "2":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        employee = Employee(name, age, emp_id, salary)
        print("\nEmployee created with name:", name, ", age:", age, ", ID:", emp_id, ", and salary: $", salary)

    elif choice == "3":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        dept = input("Enter Department: ")
        manager = Manager(name, age, emp_id, salary, dept)
        print("\nManager created with name:", name, ", age:", age, ", ID:", emp_id, ", salary: $", salary, ", and department:", dept)

    elif choice == "4":
        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        sub_choice = input("Enter your choice: ")

        if sub_choice == "1":
            if person is not None:
                print("\nPerson Details:")
                person.display()
            else:
                print("\nNo Person created yet!")

        elif sub_choice == "2":
            if employee is not None:
                print("\nEmployee Details:")
                employee.display()
            else:
                print("\nNo Employee created yet!")

        elif sub_choice == "3":
            if manager is not None:
                print("\nManager Details:")
                manager.display()
            else:
                print("\nNo Manager created yet!")

        else:
            print("\nInvalid option! Please choose 1, 2, or 3.")

    elif choice == "5":
        print("\nExiting the system. All resources have been freed.")
        print("Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number from 1 to 5.")

    print("\n--- Choose another operation ---")
