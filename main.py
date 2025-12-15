import random

def add_product():
    i = True
    while i:
        p = input("Enter the product name: ")
        cst = float(input("Enter the price: "))
        products.append(p)
        prices.append(cst)
        k = int(input("\nEnter 0 to close this section and 1 to add another product: "))
        if k == 0:
            i = False
        elif k == 1:
            continue
        else:
            print("Enter a Valid choice please!")
def view_total():
    if len(products) == 0:
        print("Add Items First!")
        return
    i = 0
    while i < len(products):
        print(f"{i+1}. {products[i]} : {prices[i]}")
        i += 1
    print()
    print(f"Grand Total: Rs.{sum(prices)}")
    
def view_list():
    if len(products) == 0:
        print("Add Items First! No items to show!")
        return
    i = 0
    while i < len(products):
        print(f"{i+1}. {products[i]}: {prices[i]}")
        i += 1

def clear_list():
    k = int(input("Enter 1 to confirm the deletion of list!  "))
    if k == 1:
        products.clear()
        prices.clear()
        print("List is cleared Successfully!")
    else:
        return

    
def discount_calculator():
    amount = float(input("Enter the total amount: "))
    discount_rate = int(input("Enter the discount rate (without %): "))
    discounted_amount = (discount_rate/100) * amount
    final_amount = amount - discounted_amount
    print(f"Initial Amount: Rs.{amount}")
    print(f"The Final Amount will be: {final_amount}")
    print(f"You saved: Rs{discounted_amount}")

def add_task():
    tsk = input("\nEnter the task you would like to add:\n")
    tasks.append(tsk)
def view_task():
    i = 0
    while i < len(tasks):
        print(f"Task {i + 1}. {tasks[i]}")
        i += 1
    if len(tasks) == 0:
        print("No Tasks Here! Enjoy the Day!")
def mark_complete():
    if len(tasks) == 0:
        print("No tasks available. Add some tasks first!")
        return
    done = int(input("Enter the task you have completed to erase it:  "))
    if done > 0 and done <= len(tasks):
        tasks.pop(done - 1)
# Function Definition
def task():
    condition = True
    while condition:
        # actions
        task_actions = ["Add a task", "View all tasks", "Mark a task as Complete", "Enter \"0\" to go back"]
        print("")
        for i in range(4):
            print(f"{i+1}. {task_actions[i]}")
        choice = int(input("What would you like to perform next:  "))
        if choice == 1: # add task
            add_task()
        elif choice == 2: # view tasks
            view_task()
        elif choice == 3: # Mark as complete (pop it)
            mark_complete()
        elif choice == 0 or choice == 4:
            condition = False
        else:
            print("Enter a Valid Choice Please!")

def expense_tracker():
    condition = True
    while condition:
        #actions
        expense_actions = ["Add a product", "View the list", "Clear the list", "View Total", "Discount Calculator", "Enter \"0\" to Exit."]
        for i in range(6):
            print(f"{i + 1}. {expense_actions[i]}")
        choice = int(input("What would you like to perform next:  "))
        if choice == 1:
            add_product()
            print()
        elif choice == 2:
            view_list()
            print("\n")
        elif choice == 3:
            clear_list()
            print("\n")
        elif choice == 4:
            view_total()
            print("\n")
        elif choice == 5:
            discount_calculator()
            print("\n")
        elif choice == 6 or choice == 0:
            condition = False
        else:
            print("Enter a Valid Choice Please!")
    # add thing
    #clear
    #total
    #discount calculator
def quote():
    index = random.randint(0, len(quotes) - 1)# form where to where?
    print("\nQuote of The Session is As Follows:\n")
    print(quotes[index])
    print()
    

# Variables
condition = True
actions = ["Task Management", "Expense Tracker", "Quote of the Day!", "Enter \"0\" to End The Program"]
products = []
prices = []
tasks = []
quotes = ["A room without books is like a body without a soul.\n― Marcus Tullius Cicero", "The more you know, the more you know, the more you don't know!", "To live is to suffer, to survive is to find some meaning in the suffering", """نہیں تیرا نشیمن قصر سلطانی کے گنبد پر
تو شاہیں ہے بسیرا کر پہاڑوں کی چٹانوں میں
""", """زندگی سے یہی گلہ ہے مجھے
تو بہت دیر سے ملا ہے مجھے

تو محبت سے کوئی چال تو چل
ہار جانے کا حوصلہ ہے مجھے

دل دھڑکتا نہیں ٹپکتا ہے
کل جو خواہش تھی آبلہ ہے مجھے

ہم سفر چاہیئے ہجوم نہیں
اک مسافر بھی قافلہ ہے مجھے

کوہ کن ہو کہ قیس ہو کہ فرازؔ
سب میں اک شخص ہی ملا ہے مجھے
"""]
print("Welcome to our Rule based AI Assistant!")

# START
# Actions
while condition:
    for i in range(4):
        print(f"{i + 1}. {actions[i]}")
    choice = int(input(("Choose Your Action Please:  ")))
    if choice == 1: # call task manager
        print("\n\nEntered to Task Management System!")
        task()
        print("\nEntered to Main Menu!")
    elif choice == 2: # Expense Tracker
        print("\n\nEntered the Expense Tracker System!")
        expense_tracker()
    elif choice == 3: # Quote of the day
        quote()
    elif choice == 0 or choice == 4:
        condition = False
    else:
        print("Enter a Valid Choice Please!")
        
