
# Personal Expense Tracker
# Final Project - Rachelle

expenses = []

menu = (
    "1. Add an expense",
    "2. View all expenses",
    "3. Show total and average",
    "4. Show unique categories",
    "5. Save and exit"
)

# This is a function displays the menu and gets the user's choice.
def show_menu(options):
    print("\nPersonal Expense Tracker")
    for option in options:
        print(option)
    choice = input("Enter your choice: ")
    return choice

# This is a function that adds an expense to my expense list.
def add_expense(expenses):
    item = input("Enter item name: ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Please enter a valid number.")
        return expenses

    if amount < 0:
        print("Amount cannot be negative.")
    else:
        expense = {
            "item": item,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)
        print("Expense added successfully.")

    return expenses

# This function displays all expenses.
# def view_expenses(expenses):
    if len(expenses) == 0:
        print("\nNo expenses found.")
        return

    print("\n--- All Expenses ---")
    for exp in expenses:
        print(f"Item: {exp['item']} | Category: {exp['category']} | Amount: ${exp['amount']:.2f}")


# This function calculates total spent and the average.
def calculate_stats(expenses):
    if len(expenses) == 0:
        print("\nNo expenses to calculate.")
        return 0.0, 0.0

    total = 0.0
    for exp in expenses:
        total += exp["amount"]

    average = total / len(expenses)
    return total, average

# This function extracts all unique categories using a set.
def get_unique_categories(expenses):
    categories = set()
    for exp in expenses:
        categories.add(exp["category"])
    return categories


# Main function to run the application and handle the user choices.
def main():
    while True:
        choice = show_menu(menu)

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total, avg = calculate_stats(expenses)
            if len(expenses) > 0:
                print(f"\nTotal spent: ${total:.2f}")
                print(f"Average expense: ${avg:.2f}")
        elif choice == "4":
            unique_cats = get_unique_categories(expenses)
            if len(unique_cats) == 0:
                print("\nNo categories recorded yet.")
            else:
                print("\nUnique Categories:")
                for cat in unique_cats:
                    print(f"- {cat}")
        elif choice == "5":
            print("\nExiting program...")
            break
        else:
            print("\nInvalid choice. Please choose 1-5.")


main()