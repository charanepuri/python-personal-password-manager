# main.py

from auth import login

from password_manager import (
    add_credential,
    view_credentials,
    search_credential,
    update_password,
    delete_credential
)

from password_generator import (
    generate_password
)

from password_strength import (
    check_password_strength
)

def display_menu():
    print("\n===== PERSONAL PASSWORD MANAGER =====")
    print("1. Add Credential")
    print("2. View Credentials")
    print("3. Search Credential")
    print("4. Update Password")
    print("5. Delete Credential")
    print("6. Generate Password")
    print("7. Check Password Strength")
    print("8. Exit")

def main():
    print("=" * 35)
    print(" PERSONAL PASSWORD MANAGER ")
    print("=" * 35)

    if not login():
        return

while True:
    display_menu()

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_credential()

    elif choice == "2":
        view_credentials()

    elif choice == "3":
        search_credential()

    elif choice == "4":
        update_password()

    elif choice == "5":
        delete_credential()

    elif choice == "6":
        try:
            length = int(
                input(
                    "\nEnter Password Length: "
                )
            )

            password = generate_password(length)

            print(
                "\nGenerated Password:",
                password
            )

        except ValueError:
            print(
                "\nPlease enter a valid number."
            )

    elif choice == "7":

        password = input(
            "\nEnter Password: "
        ).strip()

        strength = check_password_strength(
            password
        )

        print(
            f"\nPassword Strength: {strength}"
        )

        if strength == "Weak":
            print(
                "Suggestion:"
            )
            print(
                "- Use at least 8 characters"
            )
            print(
                "- Include uppercase letters"
            )
            print(
                "- Include numbers"
            )
            print(
                "- Include special characters"
            )

    elif choice == "8":
        print(
            "\nThank you for using Password Manager."
        )
        break


if __name__ == "__main__":
    main()