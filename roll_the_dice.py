import random

while(True):
    # roll the dice y/n
    confirmation = input("Do you want to roll the dice (Y/N): ").lower()
    # print(confirmation); 
    # if y then roll dice and show output
    if confirmation == 'y':
        first_random = random.randint(1,6)
        second_random = random.randint(1,6)
        print(f"You got {first_random, second_random}")
        
    # if n then quit the game
    elif confirmation == 'n':
        print("Thanks for rolling dice! Enjoy")
        break

    else:
        print("Wrong input! Please enter Y or N")
