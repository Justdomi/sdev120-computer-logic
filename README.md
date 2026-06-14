# 💼 Employee Payroll Calculator

A Streamlit web app built in Python that calculates employee payroll from an Excel database — including overtime pay, state tax, federal tax, and net pay — and saves results to a running payroll history spreadsheet.

Built as the capstone project for **SDEV 120 – Computer Logic** at Ivy Tech Community College.

---

## 🖥️ Demo

Enter an Employee ID and hours worked → get a full payroll breakdown instantly:

| Field | Description |
|---|---|
| Hourly Rate | Annual salary ÷ 2080 work hours |
| Regular Pay | Hours up to 40 × hourly rate |
| Overtime Pay | Hours over 40 × hourly rate × 1.5 |
| Gross Pay | Regular + Overtime |
| State Tax | 5.6% of gross pay |
| Federal Tax | 7.9% of gross pay |
| Net Pay | Gross pay minus total taxes |

---

## ⚙️ Requirements

- Python 3.x
- streamlit
- pandas
- openpyxl

Install dependencies:
```bash
pip install streamlit pandas openpyxl
```

---

## 🚀 How to Run

**1. Clone the repo:**
```bash
git clone https://github.com/Justdomi/sdev120-computer-logic.git
cd sdev120-computer-logic/module-08
```

**2. Run the app:**
```bash
python -m streamlit run payroll_app.py
```

**3. The app will open in your browser automatically.**

---

## 📁 File Setup

When the app opens, enter the paths to your Excel files:

- **Employee Spreadsheet** — the input database with employee names, IDs, salaries, and dependents
- **Payroll Results** — the output file where results are saved (created automatically if it doesn't exist)

The app will load the database and display all employees. You can expand the table to view them.

---

## 📊 Employee Spreadsheet Format

Your `Employee SpreadSheet.xlsx` must have these columns:

| Column | Description |
|---|---|
| Name | Employee full name |
| Employee Num | Unique employee ID number |
| Salary | Annual salary |
| Deoendents | Number of dependents |
| Years Worked | Years with the company |

---

## 🧮 How to Use

1. Enter the **Employee ID** (e.g. `12345`)
2. Enter **Hours Worked** for the pay period
3. Click **Calculate Payroll**
4. View the full breakdown — gross pay, taxes, and net pay
5. Results are automatically saved to your Payroll Results Excel file
6. Scroll down to see the full **Payroll History** table

---

## 📂 Other Files in This Module

| File | Description |
|---|---|
| `payroll_app.py` | Streamlit web app (this app) |
| `payroll_calculator.py` | Original command-line version of the payroll calculator |
| `greater_than_function.py` | Python function exercise — boolean return values |
| `my_first_python_program.py` | Intro Python script — variables and string concatenation |
| `read_excel.py` | Utility script for reading Excel files with pandas |
| `Employee SpreadSheet.xlsx` | Sample employee database |
| `Employee_Payroll_Results.xlsx` | Sample payroll results output |
| `Module_8_Exercise_1-2_Solution.docx` | File handling pseudocode assignment |

---

*Dominique White | domilwhit@gmail.com | [GitHub](https://github.com/Justdomi)*