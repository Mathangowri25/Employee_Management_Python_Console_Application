def load_employees(file_path: str):
    employees = []
    with open(file_path,mode='r',encoding='UTF-8') as f:
        for line in f:
            p = line.strip().split(',')
            if len(p) == 4:
                emp_id,name,city,salary = p
                employees.append({
                    'id' : emp_id,
                    'name' : name,
                    'city' : city,
                    'salary' : salary
                })
    return employees

def save_employees(file_path: str, emp_list: list):
    with open(file_path,mode='w',encoding='UTF-8') as f:
        for emp in emp_list:
            line = f"{emp['id']},{emp['name']},{emp['city']},{emp['salary']}\n"
            f.write(line)
