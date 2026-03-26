votes = {"Naresh": 0, "Naveen": 0, "Rakesh": 0}

while True:
    print("Vote for A / B / C or type 'exit'")
    choice = input("Your vote: ")

    if choice == "exit":
        break

    if choice in votes:
        votes[choice] += 1
        print("Vote added\n")
    else:
        print("Invalid candidate\n")


# Display votes
print("\nResults:")
for c in votes:
    print(c, ":", votes[c])

# Find winner
winner = max(votes, key=votes.get)
print("Winner is:", winner)