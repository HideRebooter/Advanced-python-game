import random
print("This is a simple Rock, Paper, Sisscors game.")
mode = input("There are two game modes in this game. \nOne is player vs player (PvP)\nThe other is player vs bot (PvB)\n selected a mode to play, PvP or PvB: ").lower()
if(mode == "pvb"):
    print("You selected to play player vs bot!")
    print("There are 3 options they are: \n1. Rock\n2. Paper\n3. Scissors")
    computer = random.choice([-1, 0, 1])
    youstr = input("Enter your choice: ").lower()
    youDict = {"scissors": 1, "paper": -1, "rock": 0}
    you = youDict[youstr]
    reverseddict= {1: "Scissors", -1: "Paper", 0: "Rock"}
    print(f"You choose {reverseddict[you]}\nComputer choose {reverseddict[computer]}")
    if computer == you:
        print("Its a draw")
    elif(computer == 1 and you == -1):
        print("You lost :(")
    elif(computer == -1 and you == 1):
        print("You won!")
    elif(computer == 1 and you == 0):
        print("You won!")
    elif(computer == 0 and you == 1):
        print("You lost :(")
    elif(computer == -1 and you == 0): 
        print("You lost :(")
    elif(computer == 0 and you == -1):
        print("You won!")
    else:
        print("Invalid input")

elif(mode == "pvp"):
    print("You selected to play player vs player!")
    print("You can play 1v1 or 1v1v1 !")
    no1_plyr = int(input("Enter how many player mode you want to play? 2 or 3: "))
    if(no1_plyr == 2):
        print("You selected to play two players mode! ")
        print("There are 3 options they are: \n1. Rock\n2. Paper\n3. Scissors")
        player1_name = input("Enter your name instead of player 1: ")
        player2_name = input("Enter your name instead of player 2: ")
        player1str = input(f"Enter your move as {player1_name}").lower()
        player2str = input(f"Enter your move as {player2_name}").lower()
        youDict = {"scissors": 1, "paper": -1, "rock": 0}
        player1 = youDict[player1str]
        player2 = youDict[player2str]
        reverseddict= {1: "Scissors", -1: "Paper", 0: "Rock"}
        print(f"{player1_name} {reverseddict[player1]}\n{player2_name} {reverseddict[player2]}")
        if(player1 == player2):
            print("Its a draw")
        elif(player1 == 1 and player2 == -1):
            print(f"{player1_name} won!")
        elif(player1 == -1 and player2 == 1):
            print(f"{player2_name} won!")
        elif(player1 == 1 and player2 == 0):
            print(f"{player2_name} won!")
        elif(player1 == 0 and player2 == 1):
            print(f"{player1_name} won!")
        elif(player1 == -1 and player2 == 0): 
            print(f"{player1_name} won!")
        elif(player1 == 0 and player2 == -1):
            print(f"{player2_name} won!")
        else:
            print("Invalid input! ")
    elif(no1_plyr == 3):
        print("You selected to play three players mode! ")
        print("There are 3 options they are: \n1. Rock\n2. Paper\n3. Scissors")
        player1_name = input("Enter your name instead of player 1: ")
        player2_name = input("Enter your name instead of player 2: ")
        player3_name = input("Enter your name instead of player 3: ")
        player1str = input(f"Enter your move as {player1_name}").lower()
        player2str = input(f"Enter your move as {player2_name}").lower()
        player3str = input(f"Enter your move as {player3_name}").lower()
        youDict = {"scissors": 1, "paper": -1, "rock": 0}
        player1 = youDict[player1str]
        player2 = youDict[player2str]
        player3 = youDict[player3str]
        reverseddict= {1: "Scissors", -1: "Paper", 0: "Rock"}
        print(f"{player1_name} {reverseddict[player1]}\n{player2_name} {reverseddict[player2]}\n{player3_name} {reverseddict[player3]}")

        if(player1 == player2 == player3):
            print("Its a draw")
        elif(player1 == 1 and player2 == 1 and player3 == 0):
            print(f"{player3_name} won!")
        elif(player1 == 1 and player2 == 1 and player3 == -1):
            print(f"{player1_name} and {player2_name} won.\nBut to decide who wins we shold run a 1v1 between {player1_name} and {player2_name}")
            
            # 1v1 FIXED
            player1str = input(f"Enter your move as {player1_name}").lower()
            player2str = input(f"Enter your move as {player2_name}").lower()
            player1 = youDict[player1str]
            player2 = youDict[player2str]
            print(f"{player1_name} {reverseddict[player1]}\n{player2_name} {reverseddict[player2]}")

            if(player1 == player2):
                print("Its a draw")
            elif(player1 == 1 and player2 == -1):
                print(f"{player1_name} won!")
            elif(player1 == -1 and player2 == 1):
                print(f"{player2_name} won!")
            elif(player1 == 1 and player2 == 0):
                print(f"{player2_name} won!")
            elif(player1 == 0 and player2 == 1):
                print(f"{player1_name} won!")
            elif(player1 == -1 and player2 == 0): 
                print(f"{player1_name} won!")
            elif(player1 == 0 and player2 == -1):
                print(f"{player2_name} won!")
            else:
                print("Invalid input! ")

        elif(player1 == 0 and player2 == 1 and player3 == 1):
            print(f"{player1_name} won!")
        elif(player1 == 1 and player2 == 0 and player3 == 1):
            print(f"{player2_name} won!")
        elif(player1 == -1 and player2 == 1 and player3 == 1):
            print(f"{player2_name} and {player3_name} won.\nBut to decide who wins we shold run a 1v1 between {player2_name} and {player3_name}")
            
            player2str = input(f"Enter your move as {player2_name}").lower()
            player3str = input(f"Enter your move as {player3_name}").lower()
            player2 = youDict[player2str]
            player3 = youDict[player3str]
            print(f"{player2_name} {reverseddict[player2]}\n{player3_name} {reverseddict[player3]}")

            if(player2 == player3):
                print("Its a draw")
            elif(player2 == 1 and player3 == -1):
                print(f"{player2_name} won!")
            elif(player2 == -1 and player3 == 1):
                print(f"{player3_name} won!")
            elif(player2 == 1 and player3 == 0):
                print(f"{player3_name} won!")
            elif(player2 == 0 and player3 == 1):
                print(f"{player2_name} won!")
            elif(player2 == -1 and player3 == 0): 
                print(f"{player2_name} won!")
            elif(player2 == 0 and player3 == -1):
                print(f"{player3_name} won!")
            else:
                print("Invalid input! ")

        elif(player1 == 1 and player2 == -1 and player3 == 1):
            player1str = input(f"Enter your move as {player1_name}").lower()
            player3str = input(f"Enter your move as {player3_name}").lower()
            player1 = youDict[player1str]
            player3 = youDict[player3str]
            print(f"{player1_name} {reverseddict[player1]}\n{player3_name} {reverseddict[player3]}")

            if(player1 == player3):
                print("Its a draw")
            elif(player1 == 1 and player3 == -1):
                print(f"{player1_name} won!")
            elif(player1 == -1 and player3 == 1):
                print(f"{player3_name} won!")
            elif(player1 == 1 and player3 == 0):
                print(f"{player3_name} won!")
            elif(player1 == 0 and player3 == 1):
                print(f"{player1_name} won!")
            elif(player1 == -1 and player3 == 0): 
                print(f"{player1_name} won!")
            elif(player1 == 0 and player3 == -1):
                print(f"{player3_name} won!")
            else:
                print("Invalid input! ")

        elif(player1 == 0 and player2 == 0 and player3 == 1):
            print(f"{player3_name} won!")
        elif(player1 == -1 and player2 == -1 and player3 == 0):
            print(f"{player3_name} won!")
        elif(player1 == -1 and player2 == 0 and player3 == -1):
            print(f"{player3_name} won!")
        elif(player1 == 0 and player2 == -1 and player3 == -1):
            print(f"{player1_name} won!")
        elif(player1 == 0 and player2 == 0 and player3 == -1):
            print(f"{player3_name} won!")
        elif(player1 == -1 and player2 == 0 and player3 == 0):
            print(f"{player1_name} won!")
        elif(player1 == 0 and player2 == -1 and player3 == 0):
            print(f"{player2_name} won!")