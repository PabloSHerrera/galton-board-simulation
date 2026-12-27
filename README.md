# Galton Board Simulation

A Galton board is a board with rows of pegs. A ball falls from the top, and at every peg it goes left or right with the same probability, until it lands in one of the bins at the bottom.

This project calculates the probability of landing in each bin of a board with 5 levels and 6 bins, in two independent ways, and compares the results:

1. **Simulation:** one million balls are dropped, and the law of large numbers gives an estimate of each probability.
2. **Markov chain:** the board is written as a chain with 21 states, and the transition matrix gives the exact probabilities after 5 steps.

## Results

Both methods agree. In this run, the largest difference is about 0.0006.

![Simulated and exact probabilities for each bin](images/comparison.png)

| Bin | Exact probability (Markov chain) |
|---|---|
| A | 0.03125 |
| B | 0.15625 |
| C | 0.31250 |
| D | 0.31250 |
| E | 0.15625 |
| F | 0.03125 |

These are the probabilities of a binomial distribution with 5 trials and p = 0.5, which is why the board draws a bell shape.

## How to run

```bash
git clone https://github.com/PabloSHerrera/galton-board-simulation.git
cd galton-board-simulation
pip install -r requirements.txt
python galton_board.py
```

## Author

Developed by Pablo Herrera in 2023 as the final project of the Probability Theory course at Universidad del Valle de Guatemala.
