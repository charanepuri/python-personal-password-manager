# auth.py

from utils import load_data, save_data

MASTER_FILE = "data/master.json"


def set_master_password():
    data = load_data(MASTER_FILE)

    if data:
        return

    print("\n===== First Time Setup =====")

    while True:
        password = input("Create Master Password: ")
        confirm = input("Confirm Password: ")

        if password == confirm:
            save_data(MASTER_FILE, {"master_password": password})
            print("Master Password Created Successfully.\n")
            break
        else:
            print("Passwords do not match. Try again.\n")


def login():
    data = load_data(MASTER_FILE)

    if not data:
        set_master_password()
        data = load_data(MASTER_FILE)

    attempts = 3

    while attempts > 0:
        password = input("Enter Master Password: ")

        if password == data["master_password"]:
            print("\nLogin Successful!\n")
            return True

        attempts -= 1
        print(f"Incorrect Password. Attempts Left: {attempts}")

    print("\nAccess Denied.")
    return False