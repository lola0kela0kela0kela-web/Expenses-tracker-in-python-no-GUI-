import json

def save_budget(budget_value):
    with open("my_budget.json", "w") as file:
        json.dump(budget_value, file, indent=4)

def load_budget():
    try:
        with open("my_budget.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return None

def load_data():
    try:
        with open("my_expenses.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data(expenses):
    with open("my_expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

def main():
    expenses = load_data()
    current_budget = load_budget()

    if current_budget is None:
        while True:
            try:
                current_budget = float(input("\nPlease enter your budget: "))
                save_budget(current_budget)
                break
            except ValueError:
                print("Invalid value, please enter a number")
                continue

    while True:
        print("\n__Menu__")
        print("1: Add a new purchase")
        print("2: View all purchases & balance")
        print("3: Remove a purchase")
        print("4: Change budget")
        print("5: Save & exit")
        choice = input("Enter a number from 1 to 5: ")

        if choice == '1':
            name_product = input("What product/service did you buy? ")
            try:
                cost = float(input("How much did it cost? "))
                new_item = {'product': name_product, 'cost': cost}
                expenses.append(new_item)
            except ValueError:
                print("Oops, please enter a number!")
                continue

        elif choice == '2':
            print("\n-- Purchase List --")
            total = 0
            for i in expenses:
                print(f"Product: {i['product']} | Cost: ${i['cost']}")
                total += i['cost']
            balance = current_budget - total
            print(f"TOTAL SPENT: ${total}")
            print(f"CURRENT BALANCE: ${balance}")

        elif choice == '3':
            for index, item in enumerate(expenses):
                print(f"{index}: {item['product']} - ${item['cost']}")
            try:
                del_choice = int(input("Enter the number of the item to delete: "))
                expenses.pop(del_choice)
                print("Item deleted.")
            except (ValueError, IndexError):
                print("Invalid selection.")

        elif choice == '4':
            try:
                current_budget = float(input("Please enter your new budget: "))
            except ValueError:
                print("Invalid input.")

        elif choice == '5':
            save_data(expenses)
            save_budget(current_budget)
            print("Data is successfully saved! Wish you a nice day!")
            break

if __name__ == "__main__":
    main()
