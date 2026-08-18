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
    

print(f"Probability that player wins if he switches to another door: {(switch_wins/num_trial)*100}")
print(f"Probability that player wins if he stays with the same door: {(stay_wins/num_trial)*100}")
