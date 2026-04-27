print("WELCOME TO EXPENSE TRACKER SYSTEM")
salary = int(input("Enter your total salary: "))
print("Now enter your expenses:")

expenses = {
    "vehicle": int(input("Enter your vehicle expenses: ")),
    "food": int(input("Enter your food expenses: ")),
    "rent": int(input("Enter your rent expenses: ")),
    "bills": int(input("Enter your bills expenses: ")),
    "payment": int(input("Enter your payment: "))}

total_expense = sum(expenses.values())
print(f"Your total expenses are: {total_expense}")

if total_expense == salary / 2:
    print("Your expenses are normal.")
elif total_expense == salary:
    print("Your expenses are equal to your salary.")
elif total_expense < salary:
    print(f"You saved {salary - total_expense}.")
else:
    print(f"You are overspending! Expenses exceed salary by {total_expense - salary}.")

