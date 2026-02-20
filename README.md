# 🏢 Employee Management Console Application

A modular, file-based **Employee Management System** built using Python.
This console application allows users to perform CRUD operations (Create, Read, Update, Delete) on employee records through a structured and user-friendly command-line interface.

---

## 📌 Project Overview

The Employee Management Application is designed using clean modular architecture. It separates business logic, utilities, and data handling into organized packages to ensure maintainability and scalability.

Employee records are stored in a local text file, making the system lightweight and easy to run without requiring a database.

---

## 🚀 Features

* ➕ Add new employees
* 📋 View all employees
* 🔍 Search employee by ID
* ✏️ Update employee details
* ❌ Delete employee records
* ✅ Input validation
* 💾 Persistent storage using text file
* 🧭 Menu-driven interface

---

## 🛠️ Tech Stack

* **Language:** Python 3
* **Architecture:** Modular structure (Services + Utils)
* **Storage:** File-based (`employees.txt`)
* **Environment:** Virtual Environment (`venv`)

---

## 📂 Project Structure

```
employee_management_app/
│
├── venv/                     # Virtual environment (DO NOT COMMIT)
│
├── app.py                    # Entry point
│
├── services/
│   ├── __init__.py
│   └── employee_service.py   # Business logic layer
│
├── utils/
│   ├── __init__.py
│   ├── file_utils.py         # File read/write operations
│   └── validation_utils.py   # Input validation functions
│
├── data/
│   └── employees.txt         # Employee data storage
│
├── requirements.txt          # Project dependencies
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/employee_management_app.git
```

### 2️⃣ Navigate to Project Directory

```bash
cd employee_management_app
```

### 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the Application

```bash
python app.py
```

---

## 🧠 Application Flow

1. The program starts from `app.py`
2. User selects options from the console menu
3. `employee_service.py` handles business logic
4. `file_utils.py` manages file operations
5. `validation_utils.py` ensures proper input validation
6. Data is stored in `data/employees.txt`

---

## 💾 Data Storage

Employee records are stored in:

```
data/employees.txt
```

The file acts as a lightweight database substitute.

---

## 🧪 Example Console Menu

```
========== Employee Management System ==========
1. Add Employee
2. View Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Exit
================================================
```

---

## 🔐 Best Practices Implemented

* Clean modular architecture
* Separation of concerns
* Reusable utility functions
* Input validation
* Persistent storage
* Virtual environment management
* `venv` excluded from version control

---

## 🚧 Future Improvements

* Replace text file with SQLite/MySQL
* Add logging system
* Implement unit testing (pytest)
* Add role-based access control
* Convert to REST API (Flask/FastAPI)
* Build GUI version