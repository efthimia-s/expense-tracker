print("Welcome to Expense Tracker!")

expenses = []

running = True
        
while running:

    print("\nAdding a new expense:")

    description = input("Please insert an expense title: ")

    amount = float(input("Please insert the amount spent:"))

    expense = {"description": description, "amount": amount}

    expenses.append(expense)

    answer = input("Would you like to add another expense? (yes/no):").lower().strip()


    if answer.lower() == "no":

      running = False

    elif answer.lower() == "yes":

        running = True

    else:

        print("Please insert yes or no.")
        

print("\nYour Expenses:")

total = 0


for expense in expenses:

    total = total + expense["amount"]

print(round(total, 3)) 

print("Thank you for using Expense Tracker!")
