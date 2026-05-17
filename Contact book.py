contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts.append({"name": name, "phone": phone})
    print("Contact saved successfully!")

def view_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        for contact in contacts:
            print(contact["name"],contact["phone"])

def search_contact():
    search_name = input("Enter name to search:")
    found = False
    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            found = True     
    if not found:
        print("Contact not found.")

while True:
    print("Welcome to Contact Book.")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Exit")
    choice = input("Choose your option: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        break
    else:
        print("Invalid choice. Please choose a valid option.")