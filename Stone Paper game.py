player1=input("Enter the player1:").lower()
player2=input("Enter the player2:").lower()
if player1 == player2:
    print("Game Tie")
elif (player1=="stone" and player2=="scissor") or (player1=="scissor" and player2=="paper") or (player1=="paper" and player2=="stone"):
    print("Player 1 is win")
else:
    print("Player 2 is win")    