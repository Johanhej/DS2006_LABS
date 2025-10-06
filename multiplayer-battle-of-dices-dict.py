
import random
import copy

print("🎲 Welcome to the Multiplayer Battle of Dices! 🎲")

# Step 1: Setup player info template
player_info = {
    "name": "",
    "email": "",
    "country": "",
    "wins": 0,
    "rolls": []
}

# Step 2: Ask how many players will play
number_of_players = 2  # You can make this input-driven later
players = []

# Step 3: Collect player details
for i in range(number_of_players):
    player = copy.deepcopy(player_info)
    player["name"] = input(f"What is the name of Player {i+1}? ")
    player["email"] = input(f"What is the e-mail of Player {i+1}? ")
    player["country"] = input(f"What is the country of Player {i+1}? ")
    players.append(player)

# Step 4: Game Loop
rounds_played = 1

while True:
    print(f"\n🎲 Round {rounds_played} 🎲")
    input("Press ENTER for all players to roll their dice...")

    # Roll dice for each player
    for player in players:
        roll = random.randint(1, 6)
        player["rolls"].append(roll)
        print(f"{player['name']} rolled: {roll}")

    # Compare the rolls (assuming 2 players for simplicity)
    p1, p2 = players[0], players[1]

    if p1["rolls"][-1] > p2["rolls"][-1]:
        p1["wins"] += 1
        print(f"{p1['name']} wins this round!")
    elif p1["rolls"][-1] < p2["rolls"][-1]:
        p2["wins"] += 1
        print(f"{p2['name']} wins this round!")
    else:
        print("It's a tie this round!")

    print(f"Score: {p1['name']} = {p1['wins']} | {p2['name']} = {p2['wins']}")

    # Check if anyone has reached 3 wins
    if p1["wins"] == 3 or p2["wins"] == 3:
        break

    rounds_played += 1

# Step 5: Final result
print("\n🏁 Final Result:")
print(f"Total rounds played: {rounds_played}")

if p1["wins"] == 3:
    print(f"🎉 {p1['name']} is the Battle of Dices Champion!")
else:
    print(f"🎉 {p2['name']} is the Battle of Dices Champion!")