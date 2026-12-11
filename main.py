def validate_message(message: str) -> bool:
    """Return True when the message contains at least one non-whitespace character."""
    return isinstance(message, str) and bool(message.strip())


def validate_key(key) -> bool:
    """Accept only an integer key from 1 through 25. Booleans are not accepted."""
    return type(key) is int and 1 <= key <= 25


def caesar_cipher(message: str, key: int, decrypt: bool = False) -> str:
    if not validate_message(message):
        raise ValueError("Message must not be empty.")
    if not validate_key(key):
        raise ValueError("Key must be an integer between 1 and 25.")

    shift = -key if decrypt else key
    result = []

    for char in message:
        if 'A' <= char <= 'Z':
            base = ord('A')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        elif 'a' <= char <= 'z':
            base = ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)

    return ''.join(result)


def encrypt_message(message: str, key: int) -> str:
    """Encrypt a message."""
    return caesar_cipher(message, key, decrypt=False)


def decrypt_message(message: str, key: int) -> str:
    """Decrypt a message."""
    return caesar_cipher(message, key, decrypt=True)


def read_non_empty_message(prompt: str) -> str:
    """Keep asking until the user enters a non-empty message."""
    while True:
        message = input(prompt)
        if validate_message(message):
            return message
        print("Error: The message must not be empty. Please try again.")


def read_valid_key() -> int:
    """Keep asking until the user enters an integer from 1 to 25."""
    while True:
        raw_key = input("Enter encryption key (1-25): ").strip()
        try:
            key = int(raw_key)
        except ValueError:
            print("Error: The key must be an integer. Please try again.")
            continue

        if validate_key(key):
            return key
        print("Error: The key must be between 1 and 25. Please try again.")


def run_program() -> None:
    """Run the interactive command-line application."""
    print("====================================")
    print("     SUBSTITUTION ENCRYPTION SYSTEM")
    print("====================================")

    while True:
        print("\nChoose an operation:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            message = read_non_empty_message("Enter the message to encrypt: ")
            key = read_valid_key()
            print("Encrypted message:", encrypt_message(message, key))
        elif choice == "2":
            message = read_non_empty_message("Enter the message to decrypt: ")
            key = read_valid_key()
            print("Decrypted message:", decrypt_message(message, key))
        elif choice == "3":
            print("Thank you for using the system.")
            break
        else:
            print("Error: Please choose 1, 2, or 3.")


if __name__ == "__main__":
    run_program()
