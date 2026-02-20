def validate_employee_id(emp_id: str):
    if type(emp_id) not in str:
        raise ValueError("Invalid Id retry coreect to enter the valid data")
    
def validate_salary(salary: float):
    if type(salary) not in (int, float):
        raise ValueError("Salary must be a numeric value.")
    if salary <= 0:
        raise ValueError("Salary must greater then zero.")

def validate_non_empty(value: str, field_name: str):
    if type(value) not in(str):
        raise ValueError(f"Value must be a string.")
    if field_name == " ":
        raise ValueError(f"Name must be a string.")