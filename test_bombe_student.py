"""Additional Phase 2 tests, independent of the instructor's public fixture."""
import unittest
from bombe_starter_simplified import (
    normalize, crib_alignments, CribMenu, BombeSimulator, CandidateChecker,
    _core_tables,
)
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib(self):
        for crib in ('', '123!'):
            with self.subTest(crib=crib):
                with self.assertRaises(ValueError):
                    BombeSimulator('ABC', crib)
                with self.assertRaises(ValueError):
                    crib_alignments('ABC', crib)
        self.assertEqual(crib_alignments('AB', 'ABCDE'), [])
        with self.assertRaises(ValueError):
            CribMenu('ABC', 'A', 0)

    def test_pair_limit_contradiction(self):
        attack = BombeSimulator('B', 'A')
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, 'AAA', 'A', 'C', max_pairs=0)

    def test_conflicting_reciprocal_deduction(self):
        # With windows AAA, the first core maps A to B, not C.
        # Guess S(A)=C for the edge A--C. Reciprocity gives S(C)=A,
        # but the core would need to map C to A, which it cannot.
        attack = BombeSimulator('C', 'A')
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, 'AAA', 'A', 'C')

    def test_nonunique_short_crib(self):
        # Find two distinct starting windows that produce the same first letter.
        seen = {}
        for suffix in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            windows = 'AA' + suffix
            cipher = make_machine(positions=windows).process_text('A')
            if cipher in seen:
                other = seen[cipher]
                break
            seen[cipher] = windows
        else:
            self.fail('Expected a collision among 26 windows and 25 outputs')
        matches = BombeSimulator(cipher, 'A').search_no_plugboard(
            orders=[ORDER], offsets=[0], positions=[other, windows])
        self.assertEqual(matches, [(ORDER, other, 0), (ORDER, windows, 0)])

    def test_crib_at_nonzero_offset(self):
        plaintext = 'PREFIXSECRET'
        cipher = make_machine(positions='ADU').process_text(plaintext)
        matches = BombeSimulator(cipher, 'SECRET').search_no_plugboard(
            orders=[ORDER], offsets=[6], positions=['AAA', 'ADU'])
        self.assertIn((ORDER, 'ADU', 6), matches)
        self.assertEqual(CandidateChecker(cipher, 'SECRET', 6).check(ORDER, 'ADU')['plaintext'], plaintext)

    def test_core_double_step(self):
        tables = _core_tables(ORDER, 'ADU', 3)
        machine = make_machine(positions='ADU')
        for table in tables:
            self.assertEqual(table[0], ord(machine.encipher_letter('A')) - 65)
            self.assertTrue(all(table[x] != x and table[table[x]] == x for x in range(26)))

    def test_ascii_only_normalization(self):
        self.assertEqual(normalize('aßéZ 123!'), 'AZ')


if __name__ == '__main__':
    unittest.main()
