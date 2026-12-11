import unittest

from main import (
    caesar_cipher,
    decrypt_message,
    encrypt_message,
    validate_key,
    validate_message,
)


class TestEncryption(unittest.TestCase):
    def test_encrypt_uppercase(self):
        self.assertEqual(encrypt_message("HELLO", 3), "KHOOR")

    def test_encrypt_lowercase(self):
        self.assertEqual(encrypt_message("hello", 3), "khoor")

    def test_decrypt_uppercase(self):
        self.assertEqual(decrypt_message("KHOOR", 3), "HELLO")

    def test_decrypt_lowercase(self):
        self.assertEqual(decrypt_message("khoor", 3), "hello")

    def test_wraparound_forward(self):
        self.assertEqual(encrypt_message("XYZ", 3), "ABC")

    def test_wraparound_backward(self):
        self.assertEqual(decrypt_message("ABC", 3), "XYZ")

    def test_key_one(self):
        self.assertEqual(encrypt_message("Zz", 1), "Aa")

    def test_key_twenty_five(self):
        self.assertEqual(encrypt_message("ABC", 25), "ZAB")

    def test_special_characters_unchanged(self):
        self.assertEqual(encrypt_message("Hello, World! 123 @#$%", 3),
                         "Khoor, Zruog! 123 @#$%")

    def test_spaces_unchanged(self):
        self.assertEqual(encrypt_message("a b  c", 1), "b c  d")

    def test_round_trip(self):
        message = "The Quick Brown Fox Jumps Over 42 Lazy Dogs!"
        for key in (1, 7, 13, 25):
            with self.subTest(key=key):
                self.assertEqual(
                    decrypt_message(encrypt_message(message, key), key), message
                )


class TestValidation(unittest.TestCase):
    def test_empty_message_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("", 3)

    def test_whitespace_message_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("    ", 3)

    def test_key_zero_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("HELLO", 0)

    def test_negative_key_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("HELLO", -3)

    def test_key_above_twenty_five_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("HELLO", 26)

    def test_non_integer_key_rejected(self):
        for bad_key in ("3", 3.5, None, True):
            with self.subTest(key=bad_key):
                with self.assertRaises(ValueError):
                    encrypt_message("HELLO", bad_key)

    def test_validate_key_boundaries(self):
        self.assertTrue(validate_key(1))
        self.assertTrue(validate_key(25))
        self.assertFalse(validate_key(0))
        self.assertFalse(validate_key(26))

    def test_validate_message(self):
        self.assertTrue(validate_message("hi"))
        self.assertFalse(validate_message("   "))


class TestCaesarCipher(unittest.TestCase):
    def test_decrypt_flag_reverses_shift(self):
        self.assertEqual(caesar_cipher("KHOOR", 3, decrypt=True), "HELLO")

    def test_single_letter(self):
        self.assertEqual(caesar_cipher("a", 1), "b")


if __name__ == "__main__":
    unittest.main()
