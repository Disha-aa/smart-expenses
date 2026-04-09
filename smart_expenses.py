import time

def check_numeric(money):
    if money <= 0:
        print("Error: Please enter a positive number.")
        raise SystemExit(0)
    return money

try:
    print("Welcome to Smart Expenses!")
    time.sleep(0.7)
    income = float(input("Enter your monthly income: "))
    check_numeric(income)
    time.sleep(0.5)
    count = int(input("How many expense categories do you have? "))
    check_numeric(count)
    time.sleep(0.5)
except ValueError:
    print("Error: Please enter valid numeric values.")
    raise SystemExit(0)

categories = []
for i in range(count):
    name = input(f"Category {i+1} name: ")
    time.sleep(0.3)
    categories.append(name)

total_spent = 0
for cat in categories:
    try:
        amount = float(input(f"How much did you spend on '{cat}'? "))
        time.sleep(0.3)
    except ValueError:
        print("Error: Invalid input. Numeric value expected.")
        raise SystemExit(0)
    total_spent += amount
    check_numeric(amount)

print(f"Total spent: {int(total_spent)}")
time.sleep(1)
balance = income - total_spent
print(f"Remaining balance: {int(balance)}")
time.sleep(1)

filename = "report.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("--- EXPENSE REPORT ---\n")
    file.write(f"Income: {income}\n")
    file.write(f"Total Spent: {total_spent}\n")
    file.write(f"Balance: {balance}\n")
    file.write("-" * 20)

print(f"Report saved to {filename}!")