import sys
import random


points = 0
comp_points = 0

while True:
    
    print(f"Points: {points}, Computer Points: {comp_points}")
    
    while True:
        print("Choose an option: (0) Quit, (1) Cooperate, (2) Betray")
        try:
            option = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input! Please enter a number (0, 1, or 2).")
            continue
        
        if option == 0:
            print("Exiting the game. Thanks for playing!")
            sys.exit()
        elif option in (1, 2):
            break
        else:
            print("Invalid choice! Please choose either 1 or 2.")

    
    if option == 1:
        print("You chose (1) Cooperate")
    elif option == 2:
        print("You chose (2) Betray")

    
    comp_option = random.randint(1, 2)
    if comp_option == 1:
        print("Computer chose (1) Cooperate")
    elif comp_option == 2:
        print("Computer chose (2) Betray")

    
    if option == 1 and comp_option == 1:
        print("Both Cooperate, win-win situation!")
        points += 3
        comp_points += 3
    elif option == 1 and comp_option == 2:
        print("Player Cooperates | Computer Betrays")
        points += 0
        comp_points += 5
    elif option == 2 and comp_option == 2:
        print("Both Betray | Mutual Loss")
        points += 1
        comp_points += 1
    elif option == 2 and comp_option == 1:
        print("Player Betrays | Computer Cooperates")
        points += 5
        comp_points += 0