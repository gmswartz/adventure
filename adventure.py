import random

room = 1
death = random.randint(1,100)

#while loop for when a user is in a room
while room != 0:
    #the beginning of the game
    if room == 1:
        print("You have entered a room with stairs up or stairs down.")
        choice = input("Are you going upstairs or downstairs? ")
        if choice == 'downstairs':
            if death > 55:
                print("Sorry, you fell into a pool of lava. Rest in peace. GAME OVER.")
                room = 0
            else:
                room = 2
                death = random.randint(1,100)
        elif choice == 'upstairs':
            room = 3
        else:
            print(choice, "was not an option. Choose 'upstairs' or 'downstairs'.")
    #if user chose downstairs and didn't die, enter room 2
    elif room == 2: #dead end
        print()
        print("Welcome to the basement! There is nothing down here. Go back.")
        choice2 = input("Type 'back' to return to room 1.")
        print()
        if choice2 == "back":
            room = 1
        else:
            print(choice2, "was not an option. try again.")
    #if user chose upstairs, enter room 3
    elif room == 3:
        print()
        print("Welcome to the loft!")
        print("You hear eerie giggling from the left and heavy footsteps from the right.")
        choice3 = input("Choose left or right.")
        if choice3 == 'left':
            if death > 35:
                print()
                print("Sorry, you got kidnapped by a leprechaun! Rest in peace. GAME OVER.")
                room = 0
            else:
                room = 4
                death = random.randint(1,100)
        elif choice3 == 'right':
            room = 5
        else:
            print(choice3, "was not an option. Choose left or right.")
    #if user chose left and didn't die, enter room 4
    elif room == 4: #dead end
        print()
        print("Welcome to the libary! There are only books here. Please return.")
        choice4 = input("Type 'back' to return.")
        if choice4 == 'back':
            room = 3
        else:
            print(choice4, "was not an option. Please type 'back'.")
    #if user chose right, enter room 5
    elif room == 5:
        print()
        print("You have entered the study.")
        print("There is a large red door and a smaller black door. Choose one.")
        choice5 = input("Choose red or black.")
        if choice5 == 'red':
            if death > 20:
                print()
                print("Sorry, you got mauled by a posessed unicorn! Rest in MANY pieces. GAME OVER.")
                room = 0
            else:
                room = 6
                death = random.randint(1,100)
        elif choice5 == 'black':
            room = 7
        else:
            print(choice5, "was not an option. Choose left or right.")
    #if user chose black, enter room 7
    elif room == 7: #dead end
        print()
        print("You have found an old and dusty room. Sorry! Nothing is here!")
        choice6 = input("Type 'back' to return.")
        if choice6 == 'back':
            room = 5
        else:
            print(choice6, "was not an option. Please type 'back'.")
    #if user chose red and didn't die, enter room 6 (winning room)
    #end of game--user wins
    elif room == 6:
        print()
        print("Welcome to the dining room!.....")
        print()
        print("CONGRATULATIONS!!!!!!!")
        print()
        print("You have found the treasure of 50000 Swiss Rolls!")
        print()
        break