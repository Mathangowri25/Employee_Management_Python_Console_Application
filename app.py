from services.employee_service import add_employee,edit_employee,delete_employee,list_employees
from utils.file_utils import load_employees,save_employees
from utils.validation_utils import validate_employee_id,validate_non_empty,validate_salary
import json
import sys

print(sys.path)

def menu():
    print("Menu Options: ")
    print("1. Add Employee ")
    print("2. Edit Employee")
    print("3. Delete Employee")
    print("4. List Employees")
    print("5. Save to File")
    print("6. Exit")
    try:
        val = int(input("Enter the your choice : "))
    except ValueError:
        print("Correct to enter the valid choice")


def main():
    employee = []
    while True:
        choice = menu()
        if choice == 1:
            emp_id = str(input("Enter the name : "))
            emp_name = str(input("Enter the name : "))
            city = str(input("Enter the name : "))
            salary = float(input("Enter the name : "))
            add_employee(employee,emp_id,emp_name,city,salary)
            print("Employee added successfully!")

        if choice == 2:
            emp_id = input("Enter Employee ID to edit: ")
            new_name = input("Enter new name : ")
            new_city = input("Enter new city : ")
            new_salary = input("Enter new salary : ")
            kwargs = {}
            kwargs["Name"] = new_name
            kwargs["City"] = new_city
            kwargs["Salary"] = float(new_salary)
            edit_employee(employee, emp_id, **kwargs)
            print("Employee updated successfully!")

        if choice == 3:
            emp_id = input("Enter Employee ID to delete: ")
            delete_employee(employee, emp_id)
            print("Employee deleted successfully!")
        
        if choice == 4:
            emps = list_employees(employee)
            if not emps:
                print("No employees found.")
            else:
                for emp in emps:
                    print(emp)

        if choice == 5:
            filename = input("Enter filename to save (default employees.json): ") or "employees.json"
            with open(filename, "w") as f:
                json.dump(employee, f, indent=4)
            print(f"Employees saved to {filename}")

        if choice == 6:
            save_choice = input("Do you want to save before exiting? (y/n): ").lower()
            if save_choice == "y":
                filename = input("Enter filename to save (default employees.json): ") or "employees.json"
                with open(filename, "w") as f:
                    json.dump(employee, f, indent=4)
                print(f"Employees saved to {filename}")
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()