expense = {}


def addExpence():
    """ this function add expences in a from of 
    pyhton dicnatory """
    print("\n")
    print("--- Add Expense ---")
    description = str(input("Enter expense description: "))
    if description == "":
        print("description can not be empty")
        return
    
    amount = int(input("Enter expense amount: ₹"))

    if description in expense:               # this will help to prevent of 2 time repitation of 
        expense[description] += amount        # same expense 
    else:
        expense[description] = amount

    print(f"Expense added successfully: {description} - ₹{amount}")


def ViewAllExpenses():
    """ this will print the dicnatory vertically """
    print("\n")
    print("--- All Expenses ---")
    if len(expense) == 0:
        print("No expenses have been added yet.")
    else:
        for key, value in expense.items():
            print(key, "-", value)


def CalculateTotalExpenses():
    """ it will calculate all expenses """
    total = 0
    print("\n")
    print("--- total Expenses ---")
    if len(expense) == 0 :
        print("Total amount spent: ₹0.00")
    else:    
        for value in expense.values():
            total += value
    print(f"Total amount spent: ₹{total:.2f}")         

isEnd = False

while not isEnd:
    print("""
===================================
       EXPENSEFLOW TRACKER
===================================
1. Add Expense
2. View All Expenses
3. Calculate Total Expenses
4. Exit
===================================
""")
    choice = int(input("choose anything from (1 to 4): "))
    if choice == 1:
        addExpence()
    elif choice == 2:
        ViewAllExpenses()
    elif choice == 3:
        CalculateTotalExpenses()
    else:
        print("\n")  
        print("Thank you for using ExpenseFlow. Goodbye!")
        isEnd = True          






