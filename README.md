# Monty Hall Problem Simulation

A simple Python script to simulate the classic **Monty Hall problem** and empirically demonstrate the counter-intuitive probabilities of switching vs. staying.

## The Problem
Suppose you're on a game show, and you're given the choice of three doors: Behind one door is a car; behind the others, goats. You pick a door, say No. 1, and the host, who knows what's behind the doors, opens another door, say No. 3, which has a goat. He then says to you, "Do you want to pick door No. 2?" Is it to your advantage to switch your choice?

## The Mathematics
* **Probability of winning if you stay:** $1/3$
* **Probability of winning if you switch:** $2/3$

While human intuition often suggests the odds become 50/50 after one door is opened, conditional probability proves that switching doubles your chances of winning.

## Code Implementation
The script runs **100,000 trials** using random sampling to simulate game outcomes, tracking win rates for both strategies.

```python
import random
num_trial = 0
switch_wins = 0
stay_wins = 0
while num_trial < 100000:
    player_choice = random.randint(1,3)
    car_door = random.randint(1,3)
    num_trial += 1
    door_opened_by_host = random.choice([d for d in [1,2,3] if d != player_choice and d != car_door ])
    choice_for_switch = [c for c in[1,2,3] if c != player_choice and c != door_opened_by_host][0]

    if player_choice == car_door:
        stay_wins += 1
    elif choice_for_switch == car_door:
        switch_wins += 1

switch_prob = (switch_wins/num_trial)*100
stay_prob = (stay_wins/num_trial)*100
    
strategies = ['Switch', 'Stay']
probabilities = [switch_prob, stay_prob]
colors = ['green', 'red']

plt.bar(strategies, probabilities, color=colors, width=0.5)

plt.title("Monty Hall Problem: Switch vs Stay")
plt.ylabel("Win Probability (%)")
plt.ylim(0, 100)

plt.show()
    

print(f"Probability that player wins if he switches to another door: {switch_prob}")
print(f"Probability that player wins if he stays with the same door: {stay_prob}")
