# Caesar Cipher - Text Encryption & Decryption System

## Project Overview

This project is a Python-based text encryption and decryption system using the **Caesar Cipher algorithm**.

It allows users to encrypt and decrypt text messages using a numerical encryption key ranging from 1 to 25.

The project provides an interactive command-line interface with input validation and error handling.

The same system is called the **Substitution Encryption System** in the SRS document and in the program menu.

Course: CS106 Software Engineering, Fall 2026
Pharos University, Faculty of Computer Science and Artificial Intelligence

## Features

- **Message Encryption:** Encrypts text using the Caesar Cipher algorithm.
- **Message Decryption:** Decrypts previously encrypted messages.
- **Custom Encryption Key:** Allows users to choose a key between 1 and 25.
- **Input Validation:** Prevents empty messages and invalid keys.
- **Error Handling:** Handles incorrect inputs and non-integer keys, and lets the user try again.
- **Character Preservation:** Keeps spaces, numbers, and special characters unchanged.
- **Interactive Menu:** Provides options to encrypt, decrypt, or exit the program.

## Technologies Used

- Python 3
- String Manipulation
- Functions
- Loops and Conditional Statements
- Exception Handling
- unittest (standard library)

## How It Works

The Caesar Cipher is a classical substitution encryption technique.

Each alphabetical character is shifted by a specified number of positions in the alphabet.

For example:

- Original Message: `HELLO`
- Encryption Key: `3`
- Encrypted Message: `KHOOR`

To decrypt the message, the same key is used in the opposite direction.

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/yaraelshabrawy-AI/Caesar-Cipher-Encryption-Decryption-System.git
   ```

2. Navigate into the project directory:

   ```
   cd Caesar-Cipher-Encryption-Decryption-System
   ```

3. Run the program:

   ```
   python main.py
   ```

The same code is also kept in the notebook `Encryption & Decryption System.ipynb`.

## How to Run the Tests

The unit tests use the built-in `unittest` module, so no extra packages are needed. Run them from the project folder:

```
python -m unittest test_caesar -v
```

## Project Structure

```
Caesar-Cipher-Encryption-Decryption-System/
│
├── main.py
├── test_caesar.py
├── Encryption & Decryption System.ipynb
├── Substitution_Encryption_System_SRS.pdf
└── README.md
```

- `main.py` is the program itself: the menu, the input validation and the cipher.
- `test_caesar.py` holds the unit tests, 21 of them.
- `Substitution_Encryption_System_SRS.pdf` is the Software Requirements Specification. It contains the functional requirements as story cards, the non-functional requirements, the system constraints, the data flow diagrams at three levels, the structure chart and the pseudocode.
- `Encryption & Decryption System.ipynb` is the notebook the code was first written in.

## Program Menu

```text
====================================
     SUBSTITUTION ENCRYPTION SYSTEM
====================================

Choose an operation:
1. Encrypt a message
2. Decrypt a message
3. Exit
```

## Learning Objectives

This project demonstrates practical implementation of:

- Basic cryptography concepts.
- Modular arithmetic.
- Python functions and code organization.
- Input validation and exception handling.
- Interactive command-line applications.
- Unit testing with unittest.

## Security Note

The Caesar Cipher is a classical educational encryption technique. It is not secure for protecting sensitive information in real-world applications.
