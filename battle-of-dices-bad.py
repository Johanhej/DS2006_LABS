import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Scores
player1_wins = 0
player2_wins = 0

# ====================
# ROUND 1
# ====================
input("\nRound 1 - Press ENTER to roll the dice...")

player1__round1_roll = random.randint(1, 6)
player2__round1_roll = random.randint(1, 6)

print("Player 1 rolled:", player1__round1_roll)
print("Player 2 rolled:", player2__round1_roll)

if player1__round1_roll > player2__round1_roll:
    player1_wins += 1
    print("Player 1 wins Round 1!")
elif player1__round1_roll < player2__round1_roll:
    player2_wins += 1
    print("Player 2 wins Round 1!")
else:
    print("Round 1 is a tie!")

print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 2
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 2 - Press ENTER to roll the dice...")

    player1__round2_roll = random.randint(1, 6)
    player2__round2_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round2_roll)
    print("Player 2 rolled:", player2__round2_roll)

    if player1__round2_roll > player2__round2_roll:
        player1_wins += 1
        print("Player 1 wins Round 2!")
    elif player1__round2_roll < player2__round2_roll:
        player2_wins += 1
        print("Player 2 wins Round 2!")
    else:
        print("Round 2 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 3
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 3 - Press ENTER to roll the dice...")

    player1__round3_roll = random.randint(1, 6)
    player2__round3_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round3_roll)
    print("Player 2 rolled:", player2__round3_roll)

    if player1__round3_roll > player2__round3_roll:
        player1_wins += 1
        print("Player 1 wins Round 3!")
    elif player1__round3_roll < player2__round3_roll:
        player2_wins += 1
        print("Player 2 wins Round 3!")
    else:
        print("Round 3 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 4
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 4 - Press ENTER to roll the dice...")

    player1__round4_roll = random.randint(1, 6)
    player2__round4_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round4_roll)
    print("Player 2 rolled:", player2__round4_roll)

    if player1__round4_roll > player2__round4_roll:
        player1_wins += 1
        print("Player 1 wins Round 4!")
    elif player1__round4_roll < player2__round4_roll:
        player2_wins += 1
        print("Player 2 wins Round 4!")
    else:
        print("Round 4 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 5
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 5 - Press ENTER to roll the dice...")

    player1__round5_roll = random.randint(1, 6)
    player2__round5_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round5_roll)
    print("Player 2 rolled:", player2__round5_roll)

    if player1__round5_roll > player2__round5_roll:
        player1_wins += 1
        print("Player 1 wins Round 5!")
    elif player1__round5_roll < player2__round5_roll:
        player2_wins += 1
        print("Player 2 wins Round 5!")
    else:
        print("Round 5 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# GAME RESULT
# ====================
print("\n🎉 Final Result 🎉")
if player1_wins == 3:
    print("🏆 Player 1 is the Battle of Dices Champion!")
elif player2_wins == 3:
    print("🏆 Player 2 is the Battle of Dices Champion!")
else:
    print("😮 No one reached 3 wins after 5 rounds! It's a draw!")

# (Optional) Summary of all rolls:
print("\n📋 Summary of Rolls:")
print("Player 1 rolls:", player1__round1_roll, player1__round2_roll, player1__round3_roll, player1__round4_roll, player1__round5_roll)
print("Player 2 rolls:", player2__round1_roll, player2__round2_roll, player2__round3_roll, player2__round4_roll, player2__round5_roll)

import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Scores
player1_wins = 0
player2_wins = 0

# ====================
# ROUND 1
# ====================
input("\nRound 1 - Press ENTER to roll the dice...")

player1__round1_roll = random.randint(1, 6)
player2__round1_roll = random.randint(1, 6)

print("Player 1 rolled:", player1__round1_roll)
print("Player 2 rolled:", player2__round1_roll)

if player1__round1_roll > player2__round1_roll:
    player1_wins += 1
    print("Player 1 wins Round 1!")
elif player1__round1_roll < player2__round1_roll:
    player2_wins += 1
    print("Player 2 wins Round 1!")
else:
    print("Round 1 is a tie!")

print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 2
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 2 - Press ENTER to roll the dice...")

    player1__round2_roll = random.randint(1, 6)
    player2__round2_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round2_roll)
    print("Player 2 rolled:", player2__round2_roll)

    if player1__round2_roll > player2__round2_roll:
        player1_wins += 1
        print("Player 1 wins Round 2!")
    elif player1__round2_roll < player2__round2_roll:
        player2_wins += 1
        print("Player 2 wins Round 2!")
    else:
        print("Round 2 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 3
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 3 - Press ENTER to roll the dice...")

    player1__round3_roll = random.randint(1, 6)
    player2__round3_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round3_roll)
    print("Player 2 rolled:", player2__round3_roll)

    if player1__round3_roll > player2__round3_roll:
        player1_wins += 1
        print("Player 1 wins Round 3!")
    elif player1__round3_roll < player2__round3_roll:
        player2_wins += 1
        print("Player 2 wins Round 3!")
    else:
        print("Round 3 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 4
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 4 - Press ENTER to roll the dice...")

    player1__round4_roll = random.randint(1, 6)
    player2__round4_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round4_roll)
    print("Player 2 rolled:", player2__round4_roll)

    if player1__round4_roll > player2__round4_roll:
        player1_wins += 1
        print("Player 1 wins Round 4!")
    elif player1__round4_roll < player2__round4_roll:
        player2_wins += 1
        print("Player 2 wins Round 4!")
    else:
        print("Round 4 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 5
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 5 - Press ENTER to roll the dice...")

    player1__round5_roll = random.randint(1, 6)
    player2__round5_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round5_roll)
    print("Player 2 rolled:", player2__round5_roll)

    if player1__round5_roll > player2__round5_roll:
        player1_wins += 1
        print("Player 1 wins Round 5!")
    elif player1__round5_roll < player2__round5_roll:
        player2_wins += 1
        print("Player 2 wins Round 5!")
    else:
        print("Round 5 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# GAME RESULT
# ====================
print("\n🎉 Final Result 🎉")
if player1_wins == 3:
    print("🏆 Player 1 is the Battle of Dices Champion!")
elif player2_wins == 3:
    print("🏆 Player 2 is the Battle of Dices Champion!")
else:
    print("😮 No one reached 3 wins after 5 rounds! It's a draw!")

# (Optional) Summary of all rolls:
print("\n📋 Summary of Rolls:")
print("Player 1 rolls:", player1__round1_roll, player1__round2_roll, player1__round3_roll, player1__round4_roll, player1__round5_roll)
print("Player 2 rolls:", player2__round1_roll, player2__round2_roll, player2__round3_roll, player2__round4_roll, player2__round5_roll)

import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Scores
player1_wins = 0
player2_wins = 0

# ====================
# ROUND 1
# ====================
input("\nRound 1 - Press ENTER to roll the dice...")

player1__round1_roll = random.randint(1, 6)
player2__round1_roll = random.randint(1, 6)

print("Player 1 rolled:", player1__round1_roll)
print("Player 2 rolled:", player2__round1_roll)

if player1__round1_roll > player2__round1_roll:
    player1_wins += 1
    print("Player 1 wins Round 1!")
elif player1__round1_roll < player2__round1_roll:
    player2_wins += 1
    print("Player 2 wins Round 1!")
else:
    print("Round 1 is a tie!")

print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 2
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 2 - Press ENTER to roll the dice...")

    player1__round2_roll = random.randint(1, 6)
    player2__round2_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round2_roll)
    print("Player 2 rolled:", player2__round2_roll)

    if player1__round2_roll > player2__round2_roll:
        player1_wins += 1
        print("Player 1 wins Round 2!")
    elif player1__round2_roll < player2__round2_roll:
        player2_wins += 1
        print("Player 2 wins Round 2!")
    else:
        print("Round 2 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 3
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 3 - Press ENTER to roll the dice...")

    player1__round3_roll = random.randint(1, 6)
    player2__round3_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round3_roll)
    print("Player 2 rolled:", player2__round3_roll)

    if player1__round3_roll > player2__round3_roll:
        player1_wins += 1
        print("Player 1 wins Round 3!")
    elif player1__round3_roll < player2__round3_roll:
        player2_wins += 1
        print("Player 2 wins Round 3!")
    else:
        print("Round 3 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 4
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 4 - Press ENTER to roll the dice...")

    player1__round4_roll = random.randint(1, 6)
    player2__round4_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round4_roll)
    print("Player 2 rolled:", player2__round4_roll)

    if player1__round4_roll > player2__round4_roll:
        player1_wins += 1
        print("Player 1 wins Round 4!")
    elif player1__round4_roll < player2__round4_roll:
        player2_wins += 1
        print("Player 2 wins Round 4!")
    else:
        print("Round 4 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 5
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 5 - Press ENTER to roll the dice...")

    player1__round5_roll = random.randint(1, 6)
    player2__round5_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round5_roll)
    print("Player 2 rolled:", player2__round5_roll)

    if player1__round5_roll > player2__round5_roll:
        player1_wins += 1
        print("Player 1 wins Round 5!")
    elif player1__round5_roll < player2__round5_roll:
        player2_wins += 1
        print("Player 2 wins Round 5!")
    else:
        print("Round 5 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# GAME RESULT
# ====================
print("\n🎉 Final Result 🎉")
if player1_wins == 3:
    print("🏆 Player 1 is the Battle of Dices Champion!")
elif player2_wins == 3:
    print("🏆 Player 2 is the Battle of Dices Champion!")
else:
    print("😮 No one reached 3 wins after 5 rounds! It's a draw!")

# (Optional) Summary of all rolls:
print("\n📋 Summary of Rolls:")
print("Player 1 rolls:", player1__round1_roll, player1__round2_roll, player1__round3_roll, player1__round4_roll, player1__round5_roll)
print("Player 2 rolls:", player2__round1_roll, player2__round2_roll, player2__round3_roll, player2__round4_roll, player2__round5_roll)

import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Scores
player1_wins = 0
player2_wins = 0

# ====================
# ROUND 1
# ====================
input("\nRound 1 - Press ENTER to roll the dice...")

player1__round1_roll = random.randint(1, 6)
player2__round1_roll = random.randint(1, 6)

print("Player 1 rolled:", player1__round1_roll)
print("Player 2 rolled:", player2__round1_roll)

if player1__round1_roll > player2__round1_roll:
    player1_wins += 1
    print("Player 1 wins Round 1!")
elif player1__round1_roll < player2__round1_roll:
    player2_wins += 1
    print("Player 2 wins Round 1!")
else:
    print("Round 1 is a tie!")

print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 2
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 2 - Press ENTER to roll the dice...")

    player1__round2_roll = random.randint(1, 6)
    player2__round2_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round2_roll)
    print("Player 2 rolled:", player2__round2_roll)

    if player1__round2_roll > player2__round2_roll:
        player1_wins += 1
        print("Player 1 wins Round 2!")
    elif player1__round2_roll < player2__round2_roll:
        player2_wins += 1
        print("Player 2 wins Round 2!")
    else:
        print("Round 2 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 3
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 3 - Press ENTER to roll the dice...")

    player1__round3_roll = random.randint(1, 6)
    player2__round3_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round3_roll)
    print("Player 2 rolled:", player2__round3_roll)

    if player1__round3_roll > player2__round3_roll:
        player1_wins += 1
        print("Player 1 wins Round 3!")
    elif player1__round3_roll < player2__round3_roll:
        player2_wins += 1
        print("Player 2 wins Round 3!")
    else:
        print("Round 3 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 4
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 4 - Press ENTER to roll the dice...")

    player1__round4_roll = random.randint(1, 6)
    player2__round4_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round4_roll)
    print("Player 2 rolled:", player2__round4_roll)

    if player1__round4_roll > player2__round4_roll:
        player1_wins += 1
        print("Player 1 wins Round 4!")
    elif player1__round4_roll < player2__round4_roll:
        player2_wins += 1
        print("Player 2 wins Round 4!")
    else:
        print("Round 4 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 5
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 5 - Press ENTER to roll the dice...")

    player1__round5_roll = random.randint(1, 6)
    player2__round5_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round5_roll)
    print("Player 2 rolled:", player2__round5_roll)

    if player1__round5_roll > player2__round5_roll:
        player1_wins += 1
        print("Player 1 wins Round 5!")
    elif player1__round5_roll < player2__round5_roll:
        player2_wins += 1
        print("Player 2 wins Round 5!")
    else:
        print("Round 5 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# GAME RESULT
# ====================
print("\n🎉 Final Result 🎉")
if player1_wins == 3:
    print("🏆 Player 1 is the Battle of Dices Champion!")
elif player2_wins == 3:
    print("🏆 Player 2 is the Battle of Dices Champion!")
else:
    print("😮 No one reached 3 wins after 5 rounds! It's a draw!")

# (Optional) Summary of all rolls:
print("\n📋 Summary of Rolls:")
print("Player 1 rolls:", player1__round1_roll, player1__round2_roll, player1__round3_roll, player1__round4_roll, player1__round5_roll)
print("Player 2 rolls:", player2__round1_roll, player2__round2_roll, player2__round3_roll, player2__round4_roll, player2__round5_roll)

import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Scores
player1_wins = 0
player2_wins = 0

# ====================
# ROUND 1
# ====================
input("\nRound 1 - Press ENTER to roll the dice...")

player1__round1_roll = random.randint(1, 6)
player2__round1_roll = random.randint(1, 6)

print("Player 1 rolled:", player1__round1_roll)
print("Player 2 rolled:", player2__round1_roll)

if player1__round1_roll > player2__round1_roll:
    player1_wins += 1
    print("Player 1 wins Round 1!")
elif player1__round1_roll < player2__round1_roll:
    player2_wins += 1
    print("Player 2 wins Round 1!")
else:
    print("Round 1 is a tie!")

print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 2
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 2 - Press ENTER to roll the dice...")

    player1__round2_roll = random.randint(1, 6)
    player2__round2_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round2_roll)
    print("Player 2 rolled:", player2__round2_roll)

    if player1__round2_roll > player2__round2_roll:
        player1_wins += 1
        print("Player 1 wins Round 2!")
    elif player1__round2_roll < player2__round2_roll:
        player2_wins += 1
        print("Player 2 wins Round 2!")
    else:
        print("Round 2 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 3
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 3 - Press ENTER to roll the dice...")

    player1__round3_roll = random.randint(1, 6)
    player2__round3_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round3_roll)
    print("Player 2 rolled:", player2__round3_roll)

    if player1__round3_roll > player2__round3_roll:
        player1_wins += 1
        print("Player 1 wins Round 3!")
    elif player1__round3_roll < player2__round3_roll:
        player2_wins += 1
        print("Player 2 wins Round 3!")
    else:
        print("Round 3 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 4
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 4 - Press ENTER to roll the dice...")

    player1__round4_roll = random.randint(1, 6)
    player2__round4_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round4_roll)
    print("Player 2 rolled:", player2__round4_roll)

    if player1__round4_roll > player2__round4_roll:
        player1_wins += 1
        print("Player 1 wins Round 4!")
    elif player1__round4_roll < player2__round4_roll:
        player2_wins += 1
        print("Player 2 wins Round 4!")
    else:
        print("Round 4 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 5
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 5 - Press ENTER to roll the dice...")

    player1__round5_roll = random.randint(1, 6)
    player2__round5_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round5_roll)
    print("Player 2 rolled:", player2__round5_roll)

    if player1__round5_roll > player2__round5_roll:
        player1_wins += 1
        print("Player 1 wins Round 5!")
    elif player1__round5_roll < player2__round5_roll:
        player2_wins += 1
        print("Player 2 wins Round 5!")
    else:
        print("Round 5 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# GAME RESULT
# ====================
print("\n🎉 Final Result 🎉")
if player1_wins == 3:
    print("🏆 Player 1 is the Battle of Dices Champion!")
elif player2_wins == 3:
    print("🏆 Player 2 is the Battle of Dices Champion!")
else:
    print("😮 No one reached 3 wins after 5 rounds! It's a draw!")

# (Optional) Summary of all rolls:
print("\n📋 Summary of Rolls:")
print("Player 1 rolls:", player1__round1_roll, player1__round2_roll, player1__round3_roll, player1__round4_roll, player1__round5_roll)
print("Player 2 rolls:", player2__round1_roll, player2__round2_roll, player2__round3_roll, player2__round4_roll, player2__round5_roll)

import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Scores
player1_wins = 0
player2_wins = 0

# ====================
# ROUND 1
# ====================
input("\nRound 1 - Press ENTER to roll the dice...")

player1__round1_roll = random.randint(1, 6)
player2__round1_roll = random.randint(1, 6)

print("Player 1 rolled:", player1__round1_roll)
print("Player 2 rolled:", player2__round1_roll)

if player1__round1_roll > player2__round1_roll:
    player1_wins += 1
    print("Player 1 wins Round 1!")
elif player1__round1_roll < player2__round1_roll:
    player2_wins += 1
    print("Player 2 wins Round 1!")
else:
    print("Round 1 is a tie!")

print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 2
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 2 - Press ENTER to roll the dice...")

    player1__round2_roll = random.randint(1, 6)
    player2__round2_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round2_roll)
    print("Player 2 rolled:", player2__round2_roll)

    if player1__round2_roll > player2__round2_roll:
        player1_wins += 1
        print("Player 1 wins Round 2!")
    elif player1__round2_roll < player2__round2_roll:
        player2_wins += 1
        print("Player 2 wins Round 2!")
    else:
        print("Round 2 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 3
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 3 - Press ENTER to roll the dice...")

    player1__round3_roll = random.randint(1, 6)
    player2__round3_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round3_roll)
    print("Player 2 rolled:", player2__round3_roll)

    if player1__round3_roll > player2__round3_roll:
        player1_wins += 1
        print("Player 1 wins Round 3!")
    elif player1__round3_roll < player2__round3_roll:
        player2_wins += 1
        print("Player 2 wins Round 3!")
    else:
        print("Round 3 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 4
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 4 - Press ENTER to roll the dice...")

    player1__round4_roll = random.randint(1, 6)
    player2__round4_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round4_roll)
    print("Player 2 rolled:", player2__round4_roll)

    if player1__round4_roll > player2__round4_roll:
        player1_wins += 1
        print("Player 1 wins Round 4!")
    elif player1__round4_roll < player2__round4_roll:
        player2_wins += 1
        print("Player 2 wins Round 4!")
    else:
        print("Round 4 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# ROUND 5
# ====================
if player1_wins < 3 and player2_wins < 3:
    input("\nRound 5 - Press ENTER to roll the dice...")

    player1__round5_roll = random.randint(1, 6)
    player2__round5_roll = random.randint(1, 6)

    print("Player 1 rolled:", player1__round5_roll)
    print("Player 2 rolled:", player2__round5_roll)

    if player1__round5_roll > player2__round5_roll:
        player1_wins += 1
        print("Player 1 wins Round 5!")
    elif player1__round5_roll < player2__round5_roll:
        player2_wins += 1
        print("Player 2 wins Round 5!")
    else:
        print("Round 5 is a tie!")

    print("Score: Player 1 -", player1_wins, ", Player 2 -", player2_wins)

# ====================
# GAME RESULT
# ====================
print("\n🎉 Final Result 🎉")
if player1_wins == 3:
    print("🏆 Player 1 is the Battle of Dices Champion!")
elif player2_wins == 3:
    print("🏆 Player 2 is the Battle of Dices Champion!")
else:
    print("😮 No one reached 3 wins after 5 rounds! It's a draw!")

# (Optional) Summary of all rolls:
print("\n Summary of Rolls:")
print("Player 1 rolls:", player1__round1_roll, player1__round2_roll, player1__round3_roll, player1__round4_roll, player1__round5_roll)
print("Player 2 rolls:", player2__round1_roll, player2__round2_roll, player2__round3_roll, player2__round4_roll, player2__round5_roll)
