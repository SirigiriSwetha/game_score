#player name
name = input("enter the player's name")
#Numeric Input Processing
num_games_played = int(input("number of games played"))
#Score Data Entry
score_entry = int(input("total score"))
#Computation
average_score = score_entry/num_games_played
print(f"Player: {name}")
print(f"Games Played: {num_games_played}")
print(f"Total Score: {score_entry}")
print(f"Average Score: {average_score}")