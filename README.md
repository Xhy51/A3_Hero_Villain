# CS 362 - Assignment 3: Hero Villain

## Overview

This project uses propositional logic to determine which political faction each crew member of the Rocinante belongs to.

## Characters and Factions

**Characters:** James Holden, Alex Kamal, Joe Miller, Naomi Nagata

**Factions:** Belters, OPA, MCRN, United Nations

Each character belongs to exactly one faction, and each faction has exactly one character.

## Given Facts

1. James Holden belongs to the **United Nations**
2. Naomi Nagata belongs to either the **Belters** or the **OPA**
3. Joe Miller is **NOT** associated with the **MCRN**

## Solution

| Character | Political System |
|-----------|-----------------|
| James Holden | United Nations |
| Alex Kamal | MCRN |
| Joe Miller | Belters or OPA |
| Naomi Nagata | Belters or OPA |

The three given facts are enough to determine that Holden is United Nations and Kamal is MCRN. Miller and Nagata are both constrained to Belters or OPA, but nothing in the given facts distinguishes which is which.

## Reasoning Summary

1. Holden = United Nations, given directly
2. Since Nagata is in Belters or OPA, Nagata cannot be MCRN
3. Miller is not MCRN, given directly
4. Holden is already United Nations, so Holden cannot be MCRN either
5. By elimination, **Kamal = MCRN**
6. The remaining factions Belters and OPA go to Miller and Nagata — both orderings are consistent with the given facts
