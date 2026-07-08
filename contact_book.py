contacts = []

def add_contact():
    print("\n---Add New Contact---")
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    print("Contact added successfully..!")

def view_contacts():
    print("\n---Contact List---")

    if not contacts:
        print("No contacts available.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print(f"Name : {contact['name']}")
        print(f"Phone : {contact['phone']}")
        print(f"Email : {contact['email']}")

def search_contact():
    print("\n---Search Contact---")
    search_name = input("Enter Name to Search: ").strip().lower()

    found = False

    for contact in contacts:
        if contact["name"].lower() == search_name:
            print("\nContact Found")
            print(f"Name : {contact['name']}")
            print(f"Phone : {contact['phone']}")
            print(f"Email : {contact['email']}")
            found = True
            break

    if not found:
        print("Contact not found.")

def delete_contact():
    print("\n---Delete Contact---")
    delete_name = input("Enter Name to Delete: ").strip().lower()

    for contact in contacts:
        if contact["name"].lower() == delete_name:
            contacts.remove(contact)
            print("Contact deleted successfully.")
            return
        
    print("Contact not found.")

while True:
    print("\n---Contact Book---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("Thank for using the Contact Book..!")
        break

    else:
        print("Invalid Choice! Please try again.") 