from logic import *
from itertools import permutations

# CS 362 - Assignment 3
# Figure out which faction each Rocinante crew member belongs to.

# Each variable is True if that character belongs to that faction.
# Format: <character>_is_<faction>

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


# Given facts:
# Fact 1: Holden is United Nations
# Fact 2: Nagata is Belters or OPA
# Fact 3: Miller is not MCRN


# Step 1: Holden is UN, so he can't also be MCRN
print("=" * 55)
print("Step 1: Holden is UN => Holden is NOT MCRN")
print("=" * 55)
step1 = ArgumentForm(
    holden_is_un >> ~holden_is_mcrn,
    holden_is_un,
    conclusion=~holden_is_mcrn
)
step1.print_truth_table()
print("Valid:", step1.is_valid(), "\n")


# Step 2: Nagata is Belters or OPA, so she can't be MCRN
print("=" * 55)
print("Step 2: Nagata is Belters or OPA => Nagata is NOT MCRN")
print("=" * 55)
step2 = ArgumentForm(
    (nagata_is_belters | nagata_is_opa) >> ~nagata_is_mcrn,
    nagata_is_belters | nagata_is_opa,
    conclusion=~nagata_is_mcrn
)
step2.print_truth_table()
print("Valid:", step2.is_valid(), "\n")


# Step 3: Someone has to be MCRN. Holden, Miller, and Nagata are all ruled out,
# so it must be Kamal.
print("=" * 55)
print("Step 3: Kamal must be MCRN (elimination)")
print("=" * 55)
someone_is_mcrn = holden_is_mcrn | kamal_is_mcrn | miller_is_mcrn | nagata_is_mcrn
step3 = ArgumentForm(
    someone_is_mcrn,
    ~holden_is_mcrn,   # ruled out in Step 1
    ~miller_is_mcrn,   # given Fact 3
    ~nagata_is_mcrn,   # ruled out in Step 2
    conclusion=kamal_is_mcrn
)
step3.print_truth_table()
print("Valid:", step3.is_valid(), "\n")


# Check all 4! = 24 permutations instead of a 16-variable truth table
FACTIONS = ['Belters', 'OPA', 'MCRN', 'United Nations']

def is_consistent(holden_f, kamal_f, miller_f, nagata_f):
    fact1 = (holden_f == 'United Nations')
    fact2 = (nagata_f in ['Belters', 'OPA'])
    fact3 = (miller_f != 'MCRN')
    return fact1 and fact2 and fact3

valid = [
    (h, k, m, n)
    for h, k, m, n in permutations(FACTIONS)
    if is_consistent(h, k, m, n)
]


# Print results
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
