# -*- coding: utf-8 -*-
"""Galton board with 5 levels and 6 bins

Final project for the Probability Theory course
Universidad del Valle de Guatemala

@author Pablo Herrera

The probability of each bin is computed in two ways:
1. Law of large numbers (simulation)
2. Markov chain
"""

# LAW OF LARGE NUMBERS
import random

BIN = []
iterations = 1000000 # large number

for i in range(iterations):
  pegs_hit = []
  level1 = 0
  level2 = random.choice([1,2])
  if level2 == 1:
    level3 = random.choice([3,4])
    if level3 == 3:
      level4 = random.choice([6,7])
      if level4 == 6:
        level5 = random.choice([10,11])
      if level4 == 7:
        level5 = random.choice([11,12])
    if level3 == 4:
      level4 = random.choice([7,8])
      if level4 == 7:
        level5 = random.choice([11,12])
      if level4 == 8:
        level5 = random.choice([12,13])
  if level2 == 2:
    level3 = random.choice([4,5])
    if level3 == 4:
      level4 = random.choice([7,8])
      if level4 == 7:
        level5 = random.choice([11,12])
      if level4 == 8:
        level5 = random.choice([12,13])
    if level3 == 5:
      level4 = random.choice([8,9])
      if level4 == 8:
        level5 = random.choice([12,13])
      if level4 == 9:
        level5 = random.choice([13,14])

  pegs_hit.append(level1)
  pegs_hit.append(level2)
  pegs_hit.append(level3)
  pegs_hit.append(level4)
  pegs_hit.append(level5)

  last_element = len(pegs_hit) - 1

  if pegs_hit[last_element] == 10:
    bin_reached = random.choice(["A", "B"])

  if pegs_hit[last_element] == 11:
    bin_reached = random.choice(["B", "C"])

  if pegs_hit[last_element] == 12:
    bin_reached = random.choice(["C", "D"])

  if pegs_hit[last_element] == 13:
    bin_reached = random.choice(["D", "E"])

  if pegs_hit[last_element] == 14:
    bin_reached = random.choice(["E", "F"])

  BIN.append(bin_reached)


BIN_A = 0
BIN_B = 0
BIN_C = 0
BIN_D = 0
BIN_E = 0
BIN_F = 0

for bin_reached in BIN:
  if bin_reached == "A":
    BIN_A += 1

  if bin_reached == "B":
    BIN_B += 1

  if bin_reached == "C":
    BIN_C += 1

  if bin_reached == "D":
    BIN_D += 1

  if bin_reached == "E":
    BIN_E += 1

  if bin_reached == "F":
    BIN_F += 1


# PROBABILITY OF EACH BIN
PA = BIN_A / iterations
PB = BIN_B / iterations
PC = BIN_C / iterations
PD = BIN_D / iterations
PE = BIN_E / iterations
PF = BIN_F / iterations

"""# **MARKOV CHAIN**"""

import numpy as np

def make_row(position1,position2):
  row = [0]*21
  row[position1] = 1/2
  row[position2] = 1/2
  return row

# rows of the transition matrix
state0 = make_row(1,2)
state1 = make_row(3,4)
state2 = make_row(4,5)
state3 = make_row(6,7)
state4 = make_row(7,8)
state5 = make_row(8,9)
state6 = make_row(10,11)
state7 = make_row(11,12)
state8 = make_row(12,13)
state9 = make_row(13,14)
state10 = make_row(15,16)
state11 = make_row(16,17)
state12 = make_row(17,18)
state13 = make_row(18,19)
state14 = make_row(19,20)
state15 = [0]*21
state15[15] = 1
state16 = [0]*21
state16[16] = 1
state17 = [0]*21
state17[17] = 1
state18 = [0]*21
state18[18] = 1
state19 = [0]*21
state19[19] = 1
state20 = [0]*21
state20[20] = 1 

# transition matrix and initial distribution (the ball starts in state 0)
transition_matrix = np.array([state0,state1,state2,state3,state4,state5,state6,state7,state8,state9,state10,state11,state12,state13,state14,state15,state16,state17,state18,state19,state20])
row_vector = [0]*21
row_vector[0] = 1

distribution = np.array([row_vector])

for i in range(5):
  distribution = distribution@transition_matrix

PA_Markov = distribution[0][15]
PB_Markov = distribution[0][16]
PC_Markov = distribution[0][17]
PD_Markov = distribution[0][18]
PE_Markov = distribution[0][19]
PF_Markov = distribution[0][20]

"""# **RESULTS**"""

import matplotlib.pyplot as plt
import pandas as pd


print("RESULTS")
print("---------------------------------------------------------------------")
print("PROBABILITIES: LAW OF LARGE NUMBERS")
print("Probability of bin A: " + str(PA))
print("Probability of bin B: " + str(PB))
print("Probability of bin C: " + str(PC))
print("Probability of bin D: " + str(PD))
print("Probability of bin E: " + str(PE))
print("Probability of bin F: " + str(PF))
print("---------------------------------------------------------------------")
print("PROBABILITIES: MARKOV CHAIN")
print("Probability of bin A: "+str(PA_Markov))
print("Probability of bin B: "+str(PB_Markov))
print("Probability of bin C: "+str(PC_Markov))
print("Probability of bin D: "+str(PD_Markov))
print("Probability of bin E: "+str(PE_Markov))
print("Probability of bin F: "+str(PF_Markov))
print("\n")


simulated_probabilities = [PA, PB, PC, PD, PE, PF]
markov_probabilities = [PA_Markov, PB_Markov, PC_Markov, PD_Markov, PE_Markov, PF_Markov]
bins = ["A", "B", "C", "D", "E", "F"]

differences = []
for i in range(6):
  differences.append(abs(simulated_probabilities[i] - markov_probabilities[i]))


comparison = {"Law of large numbers": simulated_probabilities, "Markov chain": markov_probabilities, "Difference": differences }
df = pd.DataFrame(comparison)
print("\n")
print(df)

print("\n")
positions = np.arange(len(bins))
bar_width = 0.35

plt.bar(positions - bar_width/2, simulated_probabilities, width=bar_width, label='Law of large numbers')
plt.bar(positions + bar_width/2, markov_probabilities, width=bar_width, label='Markov chain')

plt.xticks(positions, bins)
plt.xlabel('Bins')
plt.ylabel('Probability')
plt.title('Galton board: simulation vs Markov chain')
plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))

plt.show()
