def print_menu():
    print("\nTaco Palace Menu")
    print("1. Taco")
    print("2. Burrito")
    print("3. Nachos")
    print("4. Soft Drink")
    print("5. Quit")


# Function to retrieve the price of a food item based on selection
def get_price(selection):
    if selection == 1:
        return 4.50  # Taco
    elif selection == 2:
        return 6.00  # Burrito
    elif selection == 3:
        return 5.00  # Nachos
    elif selection == 4:
        return 2.95  # Soft Drink
    return 0.0


# Function to get the item name string
def get_item_name(selection):
    if selection == 1:
        return "Taco"
    elif selection == 2:
        return "Burrito"
    elif selection == 3:
        return "Nachos"
    elif selection == 4:
        return "Drink"
    return ""


# Main Application
def main():
    # Welcome Message
    print("Welcome to Taco Palace! Please view the menu below and make a selection")

    # Initialize tracking structures
    ordered_items = []
    total_price = 0.0

    # Control variable for the loop
    user_choice = 0

    # Sentinel loop structure - repeats until choice is 5
    while user_choice != 5:
        print_menu()

        # Get input and display user selection
        try:
            user_choice = int(input("User entered: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if 1 <= user_choice <= 4:
            item_name = get_item_name(user_choice)
            price = get_price(user_choice)

            print(f"You selected a {item_name}")

            # Update accumulators
            ordered_items.append(item_name)
            total_price += price

        elif user_choice == 5:
            # Quit option selected, break handled by while condition
            pass
        else:
            print("Invalid selection. Please choose an option from 1 to 5.")

    # Application summary output upon quitting
    if ordered_items:
        # Join list items nicely with "and"
        items_string = " and a ".join(ordered_items)
        print(f"\nYou ordered a {items_string}. Your total is ${total_price:.2f}")
    else:
        print(f"\nYou did not order anything. Your total is ${total_price:.2f}")


# Run the program
if __name__ == "__main__":
    main()