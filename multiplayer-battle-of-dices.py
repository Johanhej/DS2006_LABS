import random

def roll_die(sides=6):
    """Roll a die with the given number of sides."""
    return random.randint(1, sides)

# Setup
print("🎲 Welcome to Multiplayer Battle of Dices! 🎲")

# Get number of players
num_players = int(input("How many players are joining the battle? "))

# Create player list
players = []
for i in range(num_players):
    name = input(f"Enter name for Player {i+1}: ")
    players.append([name, 0])  # [name, wins]

rounds_played = 1
winning_score = 3
game_winner = None

# Game loop
while not game_winner:
    input(f"\nRound {rounds_played}: Press ENTER to roll the dice...")

    # Roll dice for each player
    rolls = []
    for player in players:
        roll = roll_die()
        rolls.append(roll)
        print(f"{player[0]} rolled: {roll}")

    # Determine the winner of this round
    max_roll = max(rolls)
    winners = [i for i, roll in enumerate(rolls) if roll == max_roll]

    if len(winners) > 1:
        print("😮 It's a tie between:", ", ".join(players[i][0] for i in winners))
    else:
        winner_index = winners[0]
        players[winner_index][1] += 1
        print(f"🏆 {players[winner_index][0]} wins this round!")

    # Print current scores
    print("Current Scoreboard:")
    for player in players:
        print(f" - {player[0]}: {player[1]} wins")

    # Check if any player reached winning score
    for player in players:
        if player[1] >= winning_score:
            game_winner = player
            break

    rounds_played += 1

# Game over
print("\n🏁 Final Result:")
print(f"Total rounds played: {rounds_played - 1}")
print(f"🎉 {game_winner[0]} is the Battle of Dices Champion with {game_winner[1]} wins!")


