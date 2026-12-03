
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
