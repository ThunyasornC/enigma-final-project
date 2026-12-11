# Enigma Final Project

## Overview

This project implements a simplified Enigma I simulator and a
Bombe-inspired cryptanalysis simulator using Python.

The project consists of two phases:

- Phase 1: Enigma encryption and decryption.
- Phase 2: Crib-based cryptanalysis and candidate verification.

## Requirements

- Python 3.10 or newer
- Python standard library only
- No external packages required

## Phase 1: Enigma Simulator

The simulator uses four cooperating classes:

- Plugboard
- Rotor
- Reflector
- EnigmaMachine

Features:

- Historical rotor wirings I, II, and III
- Reflector B
- Reciprocal plugboard connections
- Correct rotor double-stepping
- Encryption and decryption
- Input validation

### Run Phase 1

```bash
python enigma.py
```

### Run Classical Ciphers

```bash
python classical_ciphers.py
```

### Test Phase 1

```bash
python -m doctest -v enigma_starter_simplified.py
python -m unittest -v test_enigma_public_simplified.py test_enigma_student.py
```

## Phase 2: Bombe Simulator

The simulator implements crib-based cryptanalysis using
the completed Phase 1 Enigma simulator.

Features:

- Crib alignment filtering
- Crib menu construction
- Exhaustive search without a plugboard
- Rotor core permutation tables
- Reciprocal plugboard constraint propagation
- Partial candidate stops
- Full candidate verification

### Run Phase 2

```bash
python bombe_starter_simplified.py
python phase2_demo.py
```

### Test Phase 2

```bash
python -m doctest -v bombe_starter_simplified.py
python -m unittest -v test_bombe_public_simplified.py test_bombe_student.py
```

## Run All Unit Tests

```bash
python -m unittest discover -v
```

Test results:

- Phase 1 Public Tests: 9 passed
- Phase 1 Student Tests: 13 passed
- Phase 2 Public Tests: 8 passed
- Phase 2 Student Tests: 7 passed

Total: 37 tests passed.

## Project Limitations

- All rotor ring settings are fixed at A.
- Only English letters A-Z are processed by Enigma.
- The Enigma simulator is text-based.
- The Bombe simulator is a simplified educational model,
  not an exact historical Bombe simulation.
- Partial stops do not necessarily represent complete keys.
- Full candidate verification is required.

## Documentation

The written answers for Phase 1 and Phase 2 are submitted
separately as copies of the corresponding project handouts.