# CIS 106 Final Project - Shoe Inventory Tracker
# Keep track of pairs available in each shoe style, color and size.
# Each row in the CSV file represents one combination of these details.

import csv
from pathlib import Path

FILE = Path(__file__).with_name("Inventory.csv")
FIELDS = ["Style", "Color", "Size", "Pairs"]


def menu():
    """Display the available actions and get the user's selection."""
    print("\nSHOE INVENTORY")
    print("1. Add pairs")
    print("2. View inventory")
    print("3. Find a shoe")
    print("4. Delete an inventory row")
    print("5. Quit")
    return input("Choose 1-5: ").strip()


def read_text(prompt):
    """Ask again if a required field is blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")


def load_inventory():
    """Read previous inventory or start with an empty list on the first run."""
    if not FILE.exists():
        return []
    with FILE.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected inventory headings.")
        inventory = []
        for row in reader:
            if None in row or not all(row.values()) or int(row["Pairs"]) < 1:
                raise ValueError("Invalid inventory row.")
            row["Pairs"] = int(row["Pairs"])
            inventory.append(row)
        return inventory


def save_inventory(inventory):
    """Write the new inventory completely before replacing the previous file."""
    temporary = FILE.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(inventory)
    temporary.replace(FILE)


def add_shoe(inventory):
    """Add a new shoe or increase the quantity of an existing match."""
    style = read_text("Style (brand and model): ")
    color = read_text("Color: ")
    size = read_text("Size (for example W8 or M10.5): ").upper()
    while True:
        try:
            pairs = int(input("Pairs to add: "))
            if pairs > 0:
                break
        except ValueError:
            pass
        print("Enter a positive whole number.")

    for shoe in inventory:
        if (shoe["Style"].lower() == style.lower()
                and shoe["Color"].lower() == color.lower()
                and shoe["Size"].upper() == size):
            shoe["Pairs"] += pairs
            return
    inventory.append({"Style": style, "Color": color, "Size": size, "Pairs": pairs})


def view_inventory(inventory):
    """Show each shoe and count the total number of pairs displayed."""
    if not inventory:
        print("Inventory is empty.")
        return
    print(f"{'Row':<5}{'Style':<25}{'Color':<15}{'Size':<10}{'Pairs':>5}")
    total = 0
    for number, shoe in enumerate(inventory, 1):
        print(f"{number:<5}{shoe['Style']:<25}{shoe['Color']:<15}"
              f"{shoe['Size']:<10}{shoe['Pairs']:>5}")
        total += shoe["Pairs"]
    print("Total pairs:", total)


def find_shoe(inventory):
    """Display all styles containing the search term, ignoring capital letters."""
    term = read_text("Enter a brand or model: ").lower()
    matches = []
    for shoe in inventory:
        if term in shoe["Style"].lower():
            matches.append(shoe)
    if matches:
        print("Search results:")
        view_inventory(matches)
    else:
        print("No matching shoes found.")


def delete_shoe(inventory):
    """Confirm the selected inventory row before removing all its pairs."""
    view_inventory(inventory)
    if not inventory:
        return False
    try:
        number = int(input("Row to delete: "))
    except ValueError:
        print("Invalid row.")
        return False
    if number < 1 or number > len(inventory):
        print("Invalid row.")
        return False
    shoe = inventory[number - 1]
    print("Selected:", shoe["Style"], shoe["Color"], shoe["Size"])
    answer = input(f"Delete all {shoe['Pairs']} pair(s) in this row? (y/n): ")
    if answer.strip().lower() in ("y", "yes"):
        inventory.pop(number - 1)
        return True
    print("Deletion canceled.")
    return False


def main():
    """Load the inventory, repeat the menu and save each confirmed change."""
    try:
        inventory = load_inventory()
    except (OSError, ValueError, csv.Error) as error:
        print("Cannot read Inventory.csv:", error)
        return

    while True:
        choice = menu()
        if choice == "5":
            print("Goodbye!")
            break
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            find_shoe(inventory)
        elif choice in ("1", "4"):
            # Keep the current list until the revised copy is saved.
            updated = [shoe.copy() for shoe in inventory]
            if choice == "1":
                add_shoe(updated)
            elif not delete_shoe(updated):
                continue
            try:
                save_inventory(updated)
                inventory = updated
                print("Inventory saved to Inventory.csv.")
            except OSError as error:
                print("Change could not be saved:", error)
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
