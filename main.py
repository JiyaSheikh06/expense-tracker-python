from datetime import datetime
import json

# MAIN FUNCTION

def main():
        
    """ Main function that runs the expense tracker menu.
    User can add/view/calculate/analyze/search/delete/save expenses. """

    expenses = []    # Initialize empty list to store expenses

    while True:
        print('--------------------------------------')
        print("          Expense Tracker ")
        print('--------------------------------------')
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Category Based Analysis")
        print("5. Search Expense")
        print("6. Delete Expense")
        print("7. Save Expense In JSON")
        print("8. Exit")

        choice = input("\nEnter Choice: ")

        # Call corresponding functions based on user choice

        if choice == '1':
            add_new_expense(expenses) 

        elif choice == '2':
            view_all_expenses(expenses)

        elif choice == '3':
            calculate_total_expenses(expenses)

        elif choice == '4':
            category_based_analysis(expenses)

        elif choice == '5':
            search_expense(expenses)

        elif choice == '6':
            delete_expense(expenses)

        elif choice == '7':
            save_expense(expenses)

        elif choice == '8':
            print("Exiting Program...\n")
            break

        else:
            print("Invalid Choice")


# ADD NEW EXPENSE FUNCTION

id_counter = 1       # Global ID Counter

def add_new_expense(expenses):

    """ Adds new expense(s) to the expenses list.
    Validates date input and auto-increments ID for each expense. """

    global id_counter
    
    while True:
        expense_title = input('\nEnter Expense Title: ')
        amount = float(input('Enter Amount to spend: '))
        category = input('Enter category: ')

        while True:
            date = input("Enter expense date (DD-MM-YYYY): ")
            try:
                datetime.strptime(date, "%d-%m-%Y")
                break
            except ValueError:
                print("Invalid date format! Please enter date in DD-MM-YYYY format.")

        # Create expense dictionary
        expense = {
            "id": id_counter,
            "title" : expense_title,
            "amount" : amount,
            "category" : category,
            "date" : date
        }

        # Append to expenses list and increment ID counter
        expenses.append(expense)
        id_counter += 1
        
        # Option to add more expenses
        add_more = input('\nDo you want to add more expense(Yes/No)? ')
        if add_more.lower() != 'yes':
            break

    return expenses


# VIEW ALL EXPENSES FUNCTION

def view_all_expenses(expenses):

    """ Displays all expenses """
 
    if not expenses:
        print("\nNo expenses available")
        return
    
    print('\nAll Expenses')
    for expense in expenses:
        print(f"\nID: {expense['id']} | Title: {expense['title']} | Amount: {expense['amount']} | Category: {expense['category']} | Date: {expense['date']}\n")


# CALCULATE TOTAL EXPENSES FUNCTION

def calculate_total_expenses(expenses):

    """ Calculates total spending and provides AI-based spending suggestions. """

    if not expenses:
        print("\nNo expenses available")
        return
    
    total = 0
    for expense in expenses:
        total = total + expense['amount']

    print('\nTotal Transactions : ',len(expenses))
    print('Total Expense : ',total)


    # Suggestions based on total spending
    if total > 20000:
        print("\nHigh spending detected")
        print("\nSuggestion: Try saving more money.")
    elif total > 10000:
        print("\nModerate spending.")
    else:
        print("\nSpending is under control.")


# CATEGORY-BASED ANALYSIS FUNCTION

def category_based_analysis(expenses):

    """ Analyzes expenses by category.
    Shows highest/lowest expense, category totals, and provides suggestions. """

    if not expenses:
        print("\nNo expenses available")
        return

    highest_expense = expenses[0]
    lowest_expense = expenses[0]
    category_totals = {}

    for expense in expenses:
        if expense['amount'] > highest_expense['amount']:
            highest_expense = expense

        if expense['amount'] < lowest_expense['amount']:
            lowest_expense = expense

        # Category-wise totals
        category = expense['category']
        amount = expense['amount']

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    # Print analysis
    print('--------------------------------------')
    print('          Highest Expense')
    print('--------------------------------------')
    print('Highest spending Amount : ',highest_expense['amount'])
    print('Highest spending category : ',highest_expense['category'])

    print('--------------------------------------')
    print('           Lowest Expense')
    print('--------------------------------------')
    print('Lowest spending Amount : ',lowest_expense['amount'])
    print('Lowest spending category : ',lowest_expense['category'])

    print('--------------------------------------------------')
    print('           Total Expense For each category')
    print('--------------------------------------------------')
    for category,total in category_totals.items():
        print(f'{category} : {total} ')

    
    # AI-based suggestions based on highest expense

    if highest_expense['amount'] > 10000:
        print("\n Warning: You spent a very high amount!")

    if highest_expense['category'].lower() == 'food':
        print("\nSuggestion: Try reducing food expenses.")

    elif highest_expense['category'].lower() == 'shopping':
        print("\nSuggestion: Control unnecessary shopping.")

    elif highest_expense['category'].lower() == 'travel':
        print("\nSuggestion: Plan travel with a fixed budget.")

    else:
        print("\n Suggestion: Try saving more money.")


# SEARCH EXPENSE FUNCTION

def search_expense(expenses):

    """ Searches expenses by ID, title, category, or date.   """
  
    if not expenses:
        print("\nNo expenses available")
        return

    while True:
        print('\nSearch by:')
        print('1. Expense ID')
        print('2. Expense Title')
        print('3. Expense Category')
        print('4. Expense Date')

        choice = input('\nEnter Choice: ')
        keyword = input('Enter search value: ')

        found = False

        for expense in expenses:
            if choice == '1' and str(expense['id']) == keyword:
                print(expense)
                found = True
            elif choice == '2' and expense['title'].lower() == keyword.lower():
                print(expense)
                found = True
            elif choice == '3' and expense['category'].lower() == keyword.lower():
                print(expense)
                found = True
            elif choice == '4' and expense['date'] == keyword:
                print(expense)
                found = True
        if not found:
            print('Expense Not Found')
                
        search_again = input('\nDo you want to Search more expenses (Yes/No)? ')
        if search_again.lower() != 'yes':
            break


# DELETE  FUNCTION

def delete_expense(expenses):

    """ Deletes expense by ID from the list. """

    if not expenses:
        print("\nNo expenses available")
        return

    while True:

        try:
            id_to_delete = int(input("Enter Expense ID to delete: "))
        except ValueError:
            print("Invalid ID!")
            continue

        found = False
        for expense in expenses:
            if expense['id'] == id_to_delete:
                expenses.remove(expense)
                print("\nExpense deleted successfully!")
                found = True
                break
            
        if not found:
            print("No expense found with this ID")
        else: 
            view_all_expenses(expenses)

        delete_again = input('\nDo you want to delete more expenses (Yes/No)? ')
        if delete_again.lower() != 'yes':
            break


# FILE HANDLING FUNCTION

def save_expense(expenses):

    """ Saves expenses list to a JSON file. """

    if not expenses:
        print("\nNo expenses available")
        return
    
    with open('expenses.json','w')  as f:
        json.dump(expenses,f,indent=4)
    print("Expenses saved successfully!")


# RUN THE PROGRAM

main()
