# Battle of Dices is going to be an amazing 2 player game, 
# where two players face each other using only their sheer luck! 
# 
# The rules are:
# Each player throws one D6.
# The player with the highest roll wins the round.  
# The first player to win 3 times is the winner.

import random


print("🎲 Welcome to Battle of Dices! 🎲")

# Variables to keep track of the score:
player1_wins = 0
player2_wins = 0
rounds_played = 1

player1_rolls = []
player2_rolls = []

# Game loop
while player1_wins < 3 and player2_wins < 3:
    input(f"\nRound {rounds_played}: Press ENTER to roll the dice...")

    # Roll the dice first
    player1_roll = random.randint(1, 6)
    player2_roll = random.randint(1, 6)

    # Now print results
    print("Player 1 rolled:", player1_roll)
    print("Player 2 rolled:", player2_roll)

    player1_rolls.append(player1_roll)
    player1_rolls.append(player2_roll)
    input("Press ENTER to continue...")

    # Compare results
    if player1_roll > player2_roll:
        player1_wins += 1
        round_winner = "Player 1"
        print("Player 1 wins this round!")
        print("Because", player1_roll, "is greater than", player2_roll)
    elif player1_roll == player2_roll:
        round_winner = "Tie"
        print("Amaaazzinng! This round has a tie!")
    else:
        player2_wins += 1
        round_winner = "Player 2"
        print("Player 2 wins this round!")
        print("Because", player2_roll, "is greater than", player1_roll)

    print("Round winner:", round_winner)
    print("The game score is Player 1:", player1_wins, "vs. Player 2:", player2_wins)

# After the loop – someone has won!
print("\n🏁 Final Result:")
print("Total rounds played:", rounds_played)
if player1_wins == 3:
    print("🎉 Player 1 is dominating in Battle of Dices!")
else:
    print("🎉 Player 2 takes the title of being Battle of Dices Champion!")
