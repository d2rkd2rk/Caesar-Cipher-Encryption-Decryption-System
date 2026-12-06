#  Caesar Cipher – Text Encryption & Decryption System

## Project Overview
This project is a Python-based text encryption and decryption system using the **Caesar Cipher algorithm**.

It allows users to encrypt and decrypt text messages using a numerical encryption key ranging from 1 to 25.

The project provides an interactive command-line interface with input validation and error handling to ensure a smooth user experience.

##  Features
- **Message Encryption:** Encrypts text using the Caesar Cipher algorithm.
- **Message Decryption:** Decrypts previously encrypted messages.
- **Custom Encryption Key:** Allows users to choose a key between 1 and 25.
- **Input Validation:** Prevents empty messages and invalid keys.
- **Error Handling:** Handles incorrect inputs and non-integer keys.
- **Character Preservation:** Keeps spaces, numbers, and special characters unchanged.
- **Interactive Menu:** Provides options to encrypt, decrypt, or exit the program.

##  Technologies Used
- Python 3
- String Manipulation
- Functions
- Loops and Conditional Statements
- Exception Handling

##  How It Works
The Caesar Cipher is a classical substitution encryption technique.

Each alphabetical character is shifted by a specified number of positions in the alphabet.

For example:

- Original Message: `HELLO`
- Encryption Key: `3`
- Encrypted Message: `KHOOR`

To decrypt the message, the same key is used in the opposite direction.

##  How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/yaraelshabrawy-AI/caesar-cipher-encryption-system.git
   ```

2. Navigate to the project directory:

   ```bash
   cd caesar-cipher-encryption-system
   ```

3. Run the Python file:

   ```bash
   python main.py
   ```

##  Program Menu

```text
====================================
     SUBSTITUTION ENCRYPTION SYSTEM
====================================

Choose an operation:
1. Encrypt a message
2. Decrypt a message
3. Exit
```

##  Project Structure

```text
caesar-cipher-encryption-system/
│
├── main.py
└── README.md
```

##  Learning Objectives
This project demonstrates practical implementation of:

- Basic cryptography concepts.
- Modular arithmetic.
- Python functions and code organization.
- Input validation and exception handling.
- Interactive command-line applications.

## Security Note
The Caesar Cipher is a classical educational encryption technique. It is not secure for protecting sensitive information in real-world applications.
