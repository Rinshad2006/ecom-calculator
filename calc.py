name=input("enter the employee name:")
emp_id=input("enter the employee ID:")
hourly_rate=float(input("enter the hourly rate:"))
hours_worked=float(input("enter the hours worked:"))

gross_pay=hourly_rate*hours_worked

if gross_pay <= 10000:
   tax_rate = 0.10
elif gross_pay <= 20000:
   tax_rate = 0.20
else:
   tax_rate = 0.30

tax = gross_pay * tax_rate
net_pay = gross_pay - tax

print("\n-----CORPORATE PAYSLIP-----")
print("Employee name:",name)
print("Employee ID:",emp_id)
print("Gross pay:",gross_pay)
print("Tax deduction:",tax)
print("Net pay:",net_pay)