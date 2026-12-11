"""Reproduce the two synthetic intercept experiments and optional comparisons."""
from time import perf_counter
from itertools import product, islice
from bombe_starter_simplified import BombeSimulator, CandidateChecker
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')
CRIB = 'WETTERVORHERSAGE'
A = 'CLLRHUOGSYSDBJNMEBPBEVSGHYBSB'
B = 'PBFOFEPATRCLANWUMDYLLECSCMBTU'


def main():
    attack = BombeSimulator(A, CRIB)
    print('CASE A')
    print('Valid offsets:', attack.alignments())
    for offsets in ([0], None):
        start = perf_counter()
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=offsets)
        print('Offsets:', offsets if offsets is not None else 'all valid')
        print('Keys tested: 17576; elapsed seconds:', round(perf_counter() - start, 4))
        print('All matches:', matches)
        for order, windows, offset in matches:
            result = CandidateChecker(A, CRIB, offset).check(order, windows)
            print('Check:', result)
            print('Re-encryption matches:', make_machine(positions=windows, order=order).process_text(result['plaintext']) == A)
    short = BombeSimulator(A, CRIB[:2])
    start = perf_counter()
    short_matches = short.search_no_plugboard(orders=[ORDER], offsets=[0])
    print('Two-letter crib WE at offset 0: matches:', len(short_matches), '; examples:', short_matches[:5], '; seconds:', round(perf_counter() - start, 4))
    # Optional B3.3: compare equivalent methods on the first 100 keys.
    sample = [''.join(t) for t in islice(product('ABCDEFGHIJKLMNOPQRSTUVWXYZ', repeat=3), 100)]
    prefix = A[:len(CRIB)]
    start = perf_counter()
    once = [make_machine(positions=w, order=ORDER).process_text(prefix) for w in sample]
    print('Benchmark: 100 keys, one machine per key:', round(perf_counter() - start, 6), 'seconds')
    start = perf_counter()
    replay = [''.join(make_machine(positions=w, order=ORDER).process_text(prefix[:i+1])[-1]
                      for i in range(len(prefix))) for w in sample]
    print('Benchmark: 100 keys, one machine per character with prefix replay:', round(perf_counter() - start, 6), 'seconds')
    print('Benchmark outputs equal:', once == replay)
    print('CASE B')
    attack = BombeSimulator(B, CRIB)
    menu = attack.menu(0)
    print('Edges:', menu.edges)
    print('Degrees:', dict(sorted(menu.degrees().items())))
    print('Suggested letter:', menu.suggested_test_letter())
    start = perf_counter()
    stops = attack.run_menu(menu, ORDER, ['AAA', 'PRA', 'ZZZ'])
    print('Hypotheses tested: 78; elapsed seconds:', round(perf_counter() - start, 4))
    print('Surviving stops:', len(stops))
    checker = CandidateChecker(B, CRIB, 0)
    for stop in stops:
        print('Stop:', stop)
        result = checker.check(stop['order'], stop['positions'], stop['pairs'])
        print('Full hypothesis check:', result)
        print('Re-encryption matches:', make_machine(positions=stop['positions'], order=stop['order'], pairs=stop['pairs']).process_text(result['plaintext']) == B)

if __name__ == '__main__':
    main()
