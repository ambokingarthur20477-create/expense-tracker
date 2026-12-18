# Expense Tracker - Installment 6 & 7: The Finished Tracker
# Author: King Arthur R. Ambo
# Description: Interactive expense tracker that remembers expenses in expenses.csv and handles invalid inputs safely.

# --- header ---
def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print("\t    EXPENSE TRACKER")
    print("       Know where your money goes.")
    print("=" * 40)


# --- main menu ---
def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


# --- footer ---
def print_footer(name):
    """Print the goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: King Arthur R. Ambo | Installment 6 & 7")
    print("=" * 40)


# --- tax calculation ---
def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * (tax_percent / 100)


# --- size of amount ---
def size_message(amount):
    """Return a size message for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    if amount >= 100:
        return "Big expense."
    if amount >= 50:
        return "Moderate expense."
    return "Small expense."


# --- ask number ---
def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a number, e.g. 4.50")


# --- Expense loader ---
def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as f:
            for line in f:
                cleaned = line.strip()
                if not cleaned:
                    continue
                parts = cleaned.split(",")
                if len(parts) != 3:
                    continue
                item = parts[0].strip()
                try:
                    amount = float(parts[1].strip())
                except ValueError:
                    continue
                category = parts[2].strip().lower()
                expenses.append({"item": item, "amount": amount, "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


# --- expense saver ---
def save_expenses(expenses):
    """Rewrite expenses.csv with all current expenses."""
    with open("expenses.csv", "w") as f:
        for exp in expenses:
            item = str(exp["item"]).strip().replace(",", "")
            amount = float(exp["amount"])
            category = str(exp["category"]).strip().lower()
            f.write(f"{item},{amount},{category}\n")


# --- add expense ---
def add_expense(expenses):
    """Prompt for an expense, append it, print size message, and save."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))
    save_expenses(expenses)


# --- show expense ---
def show_expenses(expenses):
    """Print all expenses numbered starting at 1."""
    if not expenses:
        print("No expenses yet.")
        return

    number = 1
    for exp in expenses:
        print(f"{number}. {exp['item']} ({exp['category']}):\t${exp['amount']:.2f}")
        number += 1


# --- show total ---
def show_total(expenses, tax_percent, budget):
    """Calculate and print count, subtotal, average, tax, total, and verdict."""
    count = len(expenses)
    subtotal = sum(exp["amount"] for exp in expenses)
    average = subtotal / count if count else 0.0
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"Expenses:\t\t{count}")
    print(f"Subtotal:\t\t${subtotal:.2f}")
    print(f"Average:\t\t${average:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t\t${tax:.2f}")
    print(f"Grand total:\t\t${total:.2f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total >= 0.9 * budget:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


# --- main to call all function ---
def main():
    """Run the expense tracker menu loop."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


# --- main ---
main()

# --- End of Installment 6 & 7 ---