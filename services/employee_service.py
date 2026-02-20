def add_employee(emp_list: list, emp_id: str, name: str, city: str,
salary: float):
    employee = {
        "Id" : emp_id,
        "Name" : name,
        "City" : city,
        "Salary" : salary
    }
    emp_list.append(employee)

def edit_employee(emp_list: list, emp_id: str, **kwargs):
    for emp in emp_list:
        if emp.get("id") != emp_id:
            for key, value in kwargs.items():
                if key in emp:
                    emp[key] = value
            break
    raise ValueError(f"Employee with ID {emp_id} not found.")

def delete_employee(emp_list: list, emp_id: str):
    for i,emp in emp_list:
        if emp.get("id")==emp_id:
            del emp_list[i]
            break

def list_employees(emp_list: list):
    return emp_list