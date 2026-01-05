from storage import save_contacts


def add_contact(contacts):
    name = input("Enter name: ").strip().title()

    if name in contacts:
        print("Contact already exists.")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print("Contact added successfully.")


def view_contacts(contacts):
    if not contacts:
        print("No contacts available.")
        return

    for name in sorted(contacts):
        info = contacts[name]
        print("-" * 30)
        print(f"Name  : {name}")
        print(f"Phone : {info['phone']}")
        print(f"Email : {info['email']}")


def search_contact(contacts):
    name = input("Enter name to search: ").strip().title()

    if name in contacts:
        info = contacts[name]
        print(f"Phone : {info['phone']}")
        print(f"Email : {info['email']}")
    else:
        print("Contact not found.")


def update_contact(contacts):
    name = input("Enter name to update: ").strip().title()

    if name not in contacts:
        print("Contact does not exist.")
        return

    phone = input("Enter new phone number: ").strip()
    email = input("Enter new email: ").strip()

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print("Contact updated successfully.")


def delete_contact(contacts):
    name = input("Enter contact name to delete: ").strip().title()

    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Contact not found.")
