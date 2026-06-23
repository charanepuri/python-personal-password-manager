# 🔐 Personal Password Manager

A secure and user-friendly **Python Console Application** that helps users manage their website credentials efficiently. The application allows users to create a master password, securely store login credentials, generate strong passwords, search and update saved credentials, and check password strength.

---

## 📌 Features

- 🔑 Master Password Authentication
- ➕ Add New Credentials
- 📋 View Saved Credentials
- 🔍 Search Credentials by Website
- ✏️ Update Existing Passwords
- 🗑️ Delete Stored Credentials
- 🎲 Generate Strong Random Passwords
- 🛡️ Password Strength Checker
- 💾 Store Data Using JSON Files
- 🖥️ Menu-Driven Console Interface

---

## 🛠️ Technologies Used

- Python 3
- JSON Module
- Random Module
- String Module
- Getpass Module
- OS Module

---

## 📂 Project Structure

```text
personal-password-manager/
│
├── main.py
├── auth.py
├── password_manager.py
├── password_generator.py
├── password_strength.py
├── utils.py
├── README.md
│
└── data/
    ├── passwords.json
    └── master.json
```

---

## 🚀 Features Overview

### 🔐 Master Password Login

- Create a master password during first-time setup.
- Authenticate users before accessing credentials.
- Three login attempts for security.

### ➕ Add Credential

Store:

- Website Name
- Username
- Password

### 📋 View Credentials

Display all saved credentials in an organized format.

### 🔍 Search Credential

Search saved credentials using the website name.

### ✏️ Update Password

Modify passwords for existing credentials.

### 🗑️ Delete Credential

Remove unwanted credentials from storage.

### 🎲 Generate Password

Generate strong and random passwords with custom lengths.

### 🛡️ Password Strength Checker

Classifies passwords as:

- Weak
- Medium
- Strong

Provides suggestions to improve weak passwords.

---

## 📸 Sample Menu

```text
=================================
 PERSONAL PASSWORD MANAGER
=================================

1. Add Credential
2. View Credentials
3. Search Credential
4. Update Password
5. Delete Credential
6. Generate Password
7. Check Password Strength
8. Exit
```

---

## ▶️ Getting Started

### Clone Repository

```bash
git clone https://github.com/charanepuri/python-personal-password-manager.git
cd python-personal-password-manager
```

### Run the Application

```bash
python main.py
```

---

## 💡 Concepts Covered

- Functions and Modules
- File Handling
- JSON Data Management
- CRUD Operations
- Authentication Systems
- Exception Handling
- Lists and Dictionaries
- Random Password Generation
- String Manipulation
- Modular Programming

---

## 🎯 Learning Outcomes

By building this project, you will learn:

- How to design a modular Python application
- How to work with JSON files for data persistence
- How authentication systems work
- How CRUD operations are implemented
- How password security and validation mechanisms work
- How to organize a real-world console application

---

## 👨‍💻 Author

**Charan Teja Epuri**

- GitHub: [Profile](https://github.com/charanepuri)

- Portfolio(Django): [Link](https://portfolio-site-django.onrender.com)

- LinkedIn: [Profile](https://www.linkedin.com/in/charan-teja-972aa9231)

- Portfolio(React): [Link](https://charan-react-portfolio.vercel.app)

A beginner-friendly Python project developed to practice file handling, authentication, CRUD operations, and modular programming concepts while building a practical password management application.

⭐ If you found this project useful, consider giving it a star on GitHub!
