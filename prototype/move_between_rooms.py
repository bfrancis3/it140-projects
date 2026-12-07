"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# Set the player's starting room.
current_room = "Great Hall"
# Continue gameplay until the player exits.
while current_room != "exit":
    print(f"You are in the {current_room}")
    # Get player input and convert it to lowercase.
    command = input("Enter a direction or exit: ").strip().lower()
    # Check the command and update the player's location.
    if command == "exit":
        current_room = "exit"
    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]
    else:
        print("Invalid command. You cannot move in that direction.")

print("Thank you for playing!")
