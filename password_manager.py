# password_manager.py

import getpass

from utils import load_data, save_data

PASSWORD_FILE = "data/passwords.json"


def add_credential():
    """Add a new credential."""

    credentials = load_data(PASSWORD_FILE)

    website = input("Website: ").strip()
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ").strip()

    credential = {
        "website": website,
        "username": username,
        "password": password
    }

    credentials.append(credential)
    save_data(PASSWORD_FILE, credentials)

    print("\nCredential Added Successfully.\n")


def view_credentials():
    """Display all saved credentials."""

    credentials = load_data(PASSWORD_FILE)

    if not credentials:
        print("\nNo credentials found.\n")
        return

    print("\n===== SAVED CREDENTIALS =====")

    for index, credential in enumerate(credentials, start=1):
        print(f"\nCredential #{index}")
        print(f"Website : {credential['website']}")
        print(f"Username: {credential['username']}")
        print(f"Password: {credential['password']}")
        
def search_credential():
    """Search credentials by website."""

    credentials = load_data(PASSWORD_FILE)

    if not credentials:
        print("\nNo credentials found.\n")
        return

    website = input("\nEnter Website Name: ").strip().lower()

    found = False

    for credential in credentials:
        if credential["website"].lower() == website:
            print("\n===== CREDENTIAL FOUND =====")
            print(f"Website : {credential['website']}")
            print(f"Username: {credential['username']}")
            print(f"Password: {credential['password']}")
            found = True
            break

    if not found:
        print("\nCredential not found.")

def update_password():
    """Update password of an existing credential."""

    credentials = load_data(PASSWORD_FILE)

    if not credentials:
        print("\nNo credentials found.\n")
        return

    website = input("\nEnter Website Name: ").strip().lower()

    for credential in credentials:
        if credential["website"].lower() == website:

            print("\nCurrent Password:",
                  credential["password"])

            new_password = getpass.getpass(
                "Enter New Password: "
            ).strip()

            credential["password"] = new_password

            save_data(PASSWORD_FILE, credentials)

            print(
                "\nPassword Updated Successfully.\n"
            )
            return

    print("\nCredential not found.")

def delete_credential():
    """Delete a credential by website."""

    credentials = load_data(PASSWORD_FILE)

    if not credentials:
        print("\nNo credentials found.\n")
        return

    website = input(
        "\nEnter Website Name: "
    ).strip().lower()

    for credential in credentials:
        if credential["website"].lower() == website:

            credentials.remove(credential)
            save_data(
                PASSWORD_FILE,
                credentials
            )

            print(
                "\nCredential Deleted Successfully.\n"
            )
            return

    print("\nCredential not found.")    