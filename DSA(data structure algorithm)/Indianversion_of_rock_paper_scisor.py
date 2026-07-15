#This game is quit similar to rock, paper and scisor.
#There are three diff option for playing (1)King (2)Gun and (3)Snake.
#Basic rule 1-same option peak both side 'tie' condition satisfy.
#......rule 2-(1)king vs (2)Gun '(1)King is won'
#......rule 3-(1)king vs (3)Snake '(3)Snake is won'
#......rule 4-(2)Gun vs (3)Snake '(2)Gun is won'


#------------------------------Only Program cover all fundamental conditional flow statement concept-------------------------------------

import sys
from random import randint
Wins = 0
Loses = 0
Ties = 0
#Your chose
while True:#Main loop
    print('%sWins, %sLoses, %sTies', (Wins, Loses, Ties))
    while True:
            print("Chose any one option:=(0)Quit, (1)King, (2)Gun and (3)Snake.")
            option = int(input("Enter your option:-"))
            if option == 0:
                sys.exit() #Quit the process

            if option == 1 or option == 2 or option == 3:
                break
            print('Enter your option:-0, 1, 2, 3')    


    if option == 1:
        print("You pick (1)King")
    elif option == 2:
        print("You pick (2)Gun")
    elif option == 3:
        print("You pick (3)Snake")
    else :
        print("Invalid option, please pick correct option!") 

    #Computer chose
    Comp_choise = randint(1,3)
    print(f"Computer choice:-{Comp_choise}")
    if Comp_choise == 1:
        print("Computer pick (1)King")
    elif Comp_choise == 2:
        print("Computer pick (2)Gun")
    elif Comp_choise == 3:
        print("Computer pick (3)Snake")
    else :
        print("Invalid option, please pick correct option!") 

    #Main game conditions
    if option == Comp_choise:
        print("Game Tie, No one win")
        Ties += 1
    elif option == 1 and Comp_choise == 2:
        print("(1)King vs (2)Gun, You won!")
        Wins += 1
    elif option == 2 and Comp_choise == 3:
        print("(2)Gun vs (3)Snake, You won!")
        Wins += 1
    elif option == 3 and Comp_choise == 1:
        print("(3)Snake vs (1)King, You won!")
        Wins += 1
    elif option == 2 and Comp_choise == 1:
        print("(2)Gun vs (1)King, You lose!")
        Loses += 1
    elif option == 3 and Comp_choise == 2:
        print("(3)Snake vs (2)Gun, You lose!")
        Loses += 1
    elif option == 1 and Comp_choise == 3:
        print("(1)King vs (3)Snake, You lose!")
        Loses += 1
    else :
        print("Invalid Circumtances, Please try again!")

                        