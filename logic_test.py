from logic import *


# Some basic setup to get us started

P, Q, R = vars('P', 'Q', 'R')

(~Q).print_truth_table()      # Expect 2 rows

(P|~P).is_tautology()         # Expect True
(P&~P).is_contradiction()     # Expect True


formula1 = (P|Q)>>R
formula1.print_truth_table()  # Expect 2**n (8) rows
formula1.is_tautology()       # Expect False

formula2=(P>>Q)
formula3=(~P|Q)
formula2==formula3            # Expect True since they have the same truth table


# From Andrew Kay = https://www.youtube.com/watch?v=2eSd8kRue_s

# Modus ponens is SOUND:
modus_ponens = ArgumentForm(P>>Q, P, conclusion = Q)
modus_ponens.print_truth_table()    # Starred line means: in every row in which the premises are true, the conclusion is true
modus_ponens.is_valid()


# Fallacy of Affirming the Consequent is NOT valid:
fac = ArgumentForm(P>>Q, Q, conclusion = P)
fac.print_truth_table()
fac.is_valid()

# Modus Tollens
modus_tollens = ArgumentForm(P>>Q, ~Q, conclusion = ~P)
modus_tollens.is_valid()
modus_tollens.print_truth_table()

# Dysfunctional syllogism
dys_syllogism = ArgumentForm(P | Q, P, conclusion = ~Q)
dys_syllogism.is_valid()
dys_syllogism.print_truth_table()


# Another weird one -- in no cases are the premises true and the conclusion False, so it's valid
principle_of_explosion = ArgumentForm(False, conclusion = P)
principle_of_explosion.is_valid()
principle_of_explosion.print_truth_table()

