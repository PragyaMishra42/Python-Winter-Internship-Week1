"""
Menu-Driven Phone Book Application - Week 3 Python Internship Assignment.
Uses a Python dictionary and reusable functions to add, search, update,
and delete contacts with input validation.
"""


def add_contact(phone_book: dict[str, str], name: str, number: str) -> str:
    """Add a new contact if name and number are non-empty and not duplicated."""
    name, number = name.strip(), number.strip()
    if not name or not number:
        return "Error: Contact name and phone number cannot be empty."
    if name in phone_book:
        return f"Error: Contact '{name}' already exists (use Update instead)."
    phone_book[name] = number
    return f"Success: Added '{name}' ({number}) to phone book."


def search_contact(phone_book: dict[str, str], name: str) -> str:
    """Look up a contact by name and return the number or an error message."""
    name = name.strip()
    if not name:
        return "Error: Contact name cannot be empty."
    if name not in phone_book:
        return f"Error: Contact '{name}' was not found."
    return f"Found: {name} -> {phone_book[name]}"


def update_contact(phone_book: dict[str, str], name: str, new_number: str) -> str:
    """Update an existing contact's phone number."""
    name, new_number = name.strip(), new_number.strip()
    if not name or not new_number:
        return "Error: Contact name and new phone number cannot be empty."
    if name not in phone_book:
        return f"Error: Contact '{name}' does not exist."
    phone_book[name] = new_number
    return f"Success: Updated '{name}' to {new_number}."


def delete_contact(phone_book: dict[str, str], name: str) -> str:
    """Delete a contact by name if it exists in the phone book."""
    name = name.strip()
    if not name:
        return "Error: Contact name cannot be empty."
    if name not in phone_book:
        return f"Error: Contact '{name}' does not exist."
    removed = phone_book.pop(name)
    return f"Success: Deleted '{name}' ({removed})."


def main() -> None:
    """Run the interactive menu-driven phone book loop."""
    phone_book: dict[str, str] = {}
    while True:
        print("\n=== Phone Book Menu ===")
        print("1. Add Contact\n2. Search Contact\n3. Update Contact\n4. Delete Contact\n5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            name = input("Enter contact name: ")
            number = input("Enter phone number: ")
            print(add_contact(phone_book, name, number))
        elif choice == "2":
            print(search_contact(phone_book, input("Enter contact name to search: ")))
        elif choice == "3":
            name = input("Enter contact name to update: ")
            number = input("Enter new phone number: ")
            print(update_contact(phone_book, name, number))
        elif choice == "4":
            print(delete_contact(phone_book, input("Enter contact name to delete: ")))
        elif choice == "5":
            print("Exiting Phone Book. Goodbye!")
            break
        else:
            print("Error: Invalid menu choice. Please select an option between 1 and 5.")


if __name__ == "__main__":
    main()
