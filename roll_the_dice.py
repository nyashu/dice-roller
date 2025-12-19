import random

roll_count = 0

while(True):
    # ask to roll the dice y/n
    confirmation = input("Do you want to roll the dice (Y/N): ").lower()

    # if y then roll dice and show output
    if confirmation == 'y':
        roll_count = roll_count+1
        first_random = random.randint(1,6)
        second_random = random.randint(1,6)

        if first_random == second_random:
            print(f"Jackpot! You rolled doubles! ({first_random, second_random})")
        else:
            print(f"You got {first_random, second_random}")

    # if n then quit the game
    elif confirmation == 'n':
        print(f"You have rolled the dice {roll_count} times \nThanks for rolling dice! Enjoy")
        break

    else:
        print("Wrong input! Please enter Y or N")
