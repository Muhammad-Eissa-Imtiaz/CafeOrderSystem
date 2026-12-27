from beverage import Beverage
from food_item import FoodItem
from order import Order

def get_valid_int(prompt: str, min_val: int, max_val: int) -> int:
    """Safely reads an integer within a range."""
    while True:
        try:
            choice = int(input(prompt))
            if min_val <= choice <= max_val:
                return choice
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    current_order = Order()
    print("Welcome to QuickBite Cafe POS!")

    while True:
        print("\n--- MENU ---")
        print("1. Add Coffee ($3.50 base)")
        print("2. Add Iced Latte ($4.50 base)")
        print("3. Add Zinger Burger ($5.00 base)")
        print("4. Add Chicken Wrap ($4.00 base)")
        print("5. View Current Receipt")
        print("6. Test Deep Copy (Duplicate Order) & Exit")

        choice = get_valid_int("Choose an option (1-6): ", 1, 6)

        if choice in (1, 2):
            size_num = get_valid_int("Select size (1=Small, 2=Medium, 3=Large): ", 1, 3)
            size_map = {1: 'S', 2: 'M', 3: 'L'}
            if choice == 1:
                current_order += Beverage("Coffee", 3.50, size_map[size_num], is_cold=False)
            else:
                current_order += Beverage("Iced Latte", 4.50, size_map[size_num], is_cold=True)
            print(">> Beverage added!")

        elif choice in (3, 4):
            combo = get_valid_int("Make it a Combo with fries & drink (+$3.00)? (1=Yes, 0=No): ", 0, 1) == 1
            if choice == 3:
                current_order += FoodItem("Zinger Burger", 5.00, is_combo=combo)
            else:
                current_order += FoodItem("Chicken Wrap", 4.00, is_combo=combo)
            print(">> Food item added!")

        elif choice == 5:
            print(current_order)  # Uses __str__

        elif choice == 6:
            print("\n--- Finalizing Original Order ---")
            print(current_order)

            # Demonstrating Deep Copy
            duplicate_order = current_order.deep_copy()
            print("\n--- Duplicated Order (Deep Copy Test) ---")
            print(duplicate_order)
            print("Both orders have separate item objects and auto-incremented IDs!")
            break

if __name__ == "__main__":
    main()