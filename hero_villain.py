from logic import *
from itertools import permutations

# ============================================================
# CS 362 - Assignment 3: Hero Villain
# Spring 2026
#
# Determine which political faction each Rocinante crew member
# belongs to, using propositional logic.
#
# Characters: James Holden, Alex Kamal, Joe Miller, Naomi Nagata
# Factions:   Belters (non-terrorists), OPA (terrorists),
#             MCRN (military), United Nations
#
# Constraint: each character belongs to exactly one faction,
# and each faction is associated with exactly one character.
# ============================================================


# -- Proposition variables --
# Naming: <character>_is_<faction>
# e.g. holden_is_un = True means James Holden belongs to the UN

holden_is_mcrn, holden_is_belters, holden_is_opa, holden_is_un = vars(
    'holden_is_mcrn', 'holden_is_belters', 'holden_is_opa', 'holden_is_un'
)
kamal_is_mcrn, kamal_is_belters, kamal_is_opa, kamal_is_un = vars(
    'kamal_is_mcrn', 'kamal_is_belters', 'kamal_is_opa', 'kamal_is_un'
)
miller_is_mcrn, miller_is_belters, miller_is_opa, miller_is_un = vars(
    'miller_is_mcrn', 'miller_is_belters', 'miller_is_opa', 'miller_is_un'
)
nagata_is_mcrn, nagata_is_belters, nagata_is_opa, nagata_is_un = vars(
    'nagata_is_mcrn', 'nagata_is_belters', 'nagata_is_opa', 'nagata_is_un'
)


# -- Given facts --
#
# Fact 1: James Holden belongs to the United Nations (through his parents)
# Fact 2: Naomi Nagata is either a Belter or a member of the OPA
# Fact 3: Joe Miller is NOT associated with the MCRN


# ============================================================
# Step-by-step logical derivation
# ============================================================

print("=" * 55)
print("Step 1: Holden is UN => Holden is NOT MCRN")
print("=" * 55)
# One character, one faction. If Holden is UN, he can't also be MCRN.
# Modus ponens: (holden_is_un => ~holden_is_mcrn), holden_is_un |- ~holden_is_mcrn
step1 = ArgumentForm(
    holden_is_un >> ~holden_is_mcrn,
    holden_is_un,
    conclusion=~holden_is_mcrn
)
step1.print_truth_table()
print("Valid:", step1.is_valid(), "\n")


print("=" * 55)
print("Step 2: Nagata is Belters or OPA => Nagata is NOT MCRN")
print("=" * 55)
# If Nagata is already in {Belters, OPA}, she can't also be MCRN.
step2 = ArgumentForm(
    (nagata_is_belters | nagata_is_opa) >> ~nagata_is_mcrn,
    nagata_is_belters | nagata_is_opa,
    conclusion=~nagata_is_mcrn
)
step2.print_truth_table()
print("Valid:", step2.is_valid(), "\n")


print("=" * 55)
print("Step 3: Kamal must be MCRN (elimination)")
print("=" * 55)
# Every faction must have exactly one member, so someone is MCRN.
# We've ruled out Holden (UN), Nagata (Belters/OPA), and Miller (given).
# Only Kamal remains.
someone_is_mcrn = holden_is_mcrn | kamal_is_mcrn | miller_is_mcrn | nagata_is_mcrn
step3 = ArgumentForm(
    someone_is_mcrn,     # at least one character is MCRN
    ~holden_is_mcrn,     # not Holden (he's UN, from Step 1)
    ~miller_is_mcrn,     # not Miller (given Fact 3)
    ~nagata_is_mcrn,     # not Nagata (from Step 2)
    conclusion=kamal_is_mcrn
)
step3.print_truth_table()
print("Valid:", step3.is_valid(), "\n")


# ============================================================
# Enumerate all valid assignments
# ============================================================
# Model the problem as a bijection: each of the 4 factions maps to
# exactly one character, so valid states are permutations of the 4 factions.
# 4! = 24 permutations — far more efficient than a 16-variable truth table
# which would require 2^16 = 65536 rows.

FACTIONS = ['Belters', 'OPA', 'MCRN', 'United Nations']

def is_consistent(holden_f, kamal_f, miller_f, nagata_f):
    """Return True if this assignment satisfies all three given facts."""
    fact1 = (holden_f == 'United Nations')       # Fact 1: Holden is UN
    fact2 = (nagata_f in ['Belters', 'OPA'])     # Fact 2: Nagata is Belters or OPA
    fact3 = (miller_f != 'MCRN')                 # Fact 3: Miller is not MCRN
    return fact1 and fact2 and fact3

valid = [
    (h, k, m, n)
    for h, k, m, n in permutations(FACTIONS)
    if is_consistent(h, k, m, n)
]


# ============================================================
# Results
# ============================================================

print("=" * 55)
print("Character - Faction Assignment")
print("=" * 55)
print()

characters = ['James Holden', 'Alex Kamal', 'Joe Miller', 'Naomi Nagata']
for i, name in enumerate(characters):
    options = sorted(set(assignment[i] for assignment in valid))
    if len(options) == 1:
        result = options[0]
    else:
        result = ' or '.join(options)
    print(f"  {name:<16} ->  {result}")

print()
print(f"Total valid assignments found: {len(valid)}")
print("(Miller and Nagata split Belters/OPA, but cannot be determined further)")
