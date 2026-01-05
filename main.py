from storage.storage import load_contacts
from menu.menu import show_menu
from operations.operations import (
    add_contact,
    view_contacts,
    search_contact,
    update_contact,
    delete_contact
)


def main():
    contacts = load_contacts()

    while True:
        show_menu()

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Exited successfully.")
            break
        else:
            print("Invalid choice.")


main()