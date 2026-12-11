"""Independent tests of the completed simulator and classical ciphers."""
import unittest
from enigma import ALPHABET, ROTOR_SPECS, REFLECTOR_B, Rotor, Plugboard, Reflector, make_machine
from classical_ciphers import caesar_encrypt, caesar_decrypt, substitute, substitute_decrypt, vigenere_encrypt, vigenere_decrypt


class TestEnigmaStudent(unittest.TestCase):
    def test_invalid_plugboard(self):
        for pairs in [("AB", "BC"), ("AA",), ("A1",), ("ABC",), ("AB", "CD", "EF", "GH", "IJ", "KL", "MN", "OP", "QR", "ST", "UV")]:
            with self.subTest(pairs=pairs), self.assertRaises(ValueError):
                Plugboard(pairs)

    def test_normalized_pairs(self):
        self.assertEqual(Plugboard(("dc", "ba")).pairs, ("AB", "CD"))

    def test_invalid_position(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"], position="D")
        for value in ("?", "AA", "", 2, "ß"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                rotor.position = value
            self.assertEqual(rotor.position, "D")

    def test_all_rotor_inverses(self):
        for name, spec in ROTOR_SPECS.items():
            rotor = Rotor(name, *spec)
            for position in ALPHABET:
                rotor.position = position
                for signal in range(26):
                    self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_invalid_reflector(self):
        with self.assertRaises(ValueError):
            Reflector(ALPHABET)
        with self.assertRaises(ValueError):
            Reflector(ALPHABET[1:] + ALPHABET[0])

    def test_double_step(self):
        machine = make_machine("ADU")
        for expected in ("ADV", "AEW", "BFX"):
            machine.encipher_letter("Z")
            self.assertEqual(machine.positions, expected)

    def test_nonletters_and_state(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("!?123 ไทย é ß"), "")
        self.assertEqual(machine.positions, "AAA")
        self.assertEqual(machine.process_text("Hello, World! 123"), "ILBDAAMTAZ")
        self.assertEqual(machine.positions, "AAK")

    def test_round_trip(self):
        options = dict(positions="MCK", pairs=("AB", "CD", "EF"), order=("III", "I", "II"))
        ciphertext = make_machine(**options).process_text("Attack at dawn!")
        self.assertEqual(make_machine(**options).process_text(ciphertext), "ATTACKATDAWN")

    def test_atomic_reset(self):
        machine = make_machine("MCK")
        for invalid in ("AßA", "AA", "A?A"):
            with self.assertRaises(ValueError):
                make_machine(invalid)
        with self.assertRaises(ValueError):
            machine.set_positions("Z?A")
        self.assertEqual(machine.positions, "MCK")
        machine.set_positions("adu")
        self.assertEqual(machine.positions, "ADU")

    def test_no_self_encryption(self):
        for letter in ALPHABET:
            self.assertNotEqual(make_machine("ADU", pairs=("AB", "CD")).encipher_letter(letter), letter)

    def test_chunked_processing(self):
        machine = make_machine("ADU")
        self.assertEqual(machine.process_text("HELLO") + machine.process_text("WORLD"), make_machine("ADU").process_text("HELLOWORLD"))

    def test_reference_vectors(self):
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")

    def test_classical_ciphers(self):
        cipher = "QWERTYUIOPASDFGHJKLZXCVBNM"
        self.assertEqual(caesar_encrypt("Hello!", 3), "KHOOR!")
        self.assertEqual(caesar_decrypt("KHOOR!", 3), "HELLO!")
        self.assertEqual(caesar_encrypt("HELLO", 26), "HELLO")
        self.assertEqual(substitute("HELLO", cipher), "ITSSG")
        self.assertEqual(substitute_decrypt("ITSSG", cipher), "HELLO")
        self.assertEqual(vigenere_encrypt("HE LLO!", "KEY"), "RI JVS!")
        self.assertEqual(vigenere_decrypt("RI JVS!", "KEY"), "HE LLO!")


if __name__ == "__main__":
    unittest.main()
