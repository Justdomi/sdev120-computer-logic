import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Employee Payroll Calculator", page_icon="💼", layout="centered")

st.title("💼 Employee Payroll Calculator")
st.markdown("*SDEV 120 – Dominique White | Ivy Tech Community College*")
st.divider()

st.subheader("📂 File Setup")
excel_path = st.text_input("Path to Employee Spreadsheet", value=r"C:\Users\domil\OneDrive\Desktop\sdev120-computer-logic\Employee SpreadSheet.xlsx")
output_path = st.text_input("Path to Save Payroll Results", value=r"C:\Users\domil\OneDrive\Desktop\sdev120-computer-logic\Employee_Payroll_Results.xlsx")

employeeDatabase = None

if excel_path and os.path.exists(excel_path):
    try:
        employeeDatabase = pd.read_excel(excel_path, engine='openpyxl')
        st.success(f"✅ Loaded {len(employeeDatabase)} employees")
        with st.expander("View Employee Database"):
            st.dataframe(employeeDatabase)
    except Exception as e:
        st.error(f"Error loading file: {e}")
else:
    st.warning("⚠️ Enter a valid path to your Employee Spreadsheet above.")

st.divider()
st.subheader("🧾 Enter Payroll Information")

col1, col2 = st.columns(2)
with col1:
    employee_id = st.number_input("Employee ID", min_value=1, step=1, value=None, placeholder="Enter ID...")
with col2:
    hours_worked = st.number_input("Hours Worked", min_value=0.0, step=0.5, value=None, placeholder="e.g. 42.5")

calculate = st.button("Calculate Payroll", type="primary", use_container_width=True)

if calculate:
    if employeeDatabase is None:
        st.error("Please load a valid employee spreadsheet first.")
    elif employee_id is None or hours_worked is None:
        st.error("Please enter both Employee ID and Hours Worked.")
    else:
        # Show actual column names for debugging
        emp_col = "Employee Num"
        dep_col = "Deoendents"

        if emp_col not in employeeDatabase.columns:
            st.error(f"Column '{emp_col}' not found. Columns are: {list(employeeDatabase.columns)}")
        elif int(employee_id) not in employeeDatabase[emp_col].values:
            st.error(f"Employee ID {int(employee_id)} not found.")
        else:
            record = employeeDatabase[employeeDatabase[emp_col] == int(employee_id)].iloc[0]
            name_parts = record['Name'].split()
            firstName = name_parts[0]
            lastName = " ".join(name_parts[1:]) if len(name_parts) > 1 else ""
            dependents = record[dep_col]
            salary = record['Salary']

            hourlyRate = salary / 2080
            if hours_worked <= 40:
                regularPay = hours_worked * hourlyRate
                overtimePay = 0
                overtimeHours = 0
            else:
                regularPay = 40 * hourlyRate
                overtimeHours = hours_worked - 40
                overtimePay = overtimeHours * hourlyRate * 1.5

            grossPay = regularPay + overtimePay
            stateTax = grossPay * 0.056
            federalTax = grossPay * 0.079
            totalTax = stateTax + federalTax
            netPay = grossPay - totalTax

            st.divider()
            st.subheader(f"📋 Results for {firstName} {lastName}")

            col1, col2, col3 = st.columns(3)
            col1.metric("Employee ID", int(employee_id))
            col2.metric("Dependents", int(dependents))
            col3.metric("Hourly Rate", f"${hourlyRate:.2f}")

            col1, col2, col3 = st.columns(3)
            col1.metric("Hours Worked", hours_worked)
            col2.metric("Overtime Hours", overtimeHours)
            col3.metric("Gross Pay", f"${grossPay:.2f}")

            col1, col2, col3 = st.columns(3)
            col1.metric("State Tax (5.6%)", f"${stateTax:.2f}")
            col2.metric("Federal Tax (7.9%)", f"${federalTax:.2f}")
            col3.metric("Net Pay", f"${netPay:.2f}", delta=f"-${totalTax:.2f} taxes")

            new_record = {
                "Name": f"{firstName} {lastName}",
                "Employee Num": int(employee_id),
                "Salary": salary,
                "Dependents": int(dependents),
                "Hours Worked": hours_worked,
                "Hourly Rate": round(hourlyRate, 2),
                "Gross Pay": round(grossPay, 2),
                "State Tax": round(stateTax, 2),
                "Federal Tax": round(federalTax, 2),
                "Net Pay": round(netPay, 2)
            }

            try:
                if os.path.exists(output_path):
                    results_df = pd.read_excel(output_path)
                    results_df = pd.concat([results_df, pd.DataFrame([new_record])], ignore_index=True)
                else:
                    results_df = pd.DataFrame([new_record])
                results_df.to_excel(output_path, index=False)
                st.success(f"✅ Results saved to {output_path}")
                st.subheader("📊 Payroll History")
                st.dataframe(results_df, use_container_width=True)
            except Exception as e:
                st.warning(f"Could not save to Excel: {e}")
