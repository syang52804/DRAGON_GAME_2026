# -*- coding: utf-8 -*-
# Sera Yang :)

"""
Candy Realm Adventures: Defeating the Dragon
Collect all 6 sacred relics before facing the Chocolate Bark Lindwyrm.
If you face the dragon without all of the items, you lose!!!
"""

def instructions(playName):
    # Explains game and instructions
    print("\n" + "=" * 60)
    print(f"You are {playName}.")
    print("In a world of cotton candy clouds and strawberry bonbons,")
    print("you must defeat the Chocolate Bark Lindwyrm.")
    print("Collect all 6 sacred relics before entering the volcano to defeat the dragon.")
    print("\nCommands:")
    print("1. go North")
    print("2. go South")
    print("3. go East")
    print("4. go West")
    print("5. get [item name]")
    print("=" * 60)


def status(currentRoom, inventory, rooms):
    # Shows location, inventory, and room item
    print(f"\nYou are at {currentRoom}")
    print(f"Inventory: {inventory}")

    if 'item' in rooms[currentRoom] and rooms[currentRoom]['item'] != 'the Chocolate Bark Lindwyrm':
        print(f"You see {rooms[currentRoom]['item']}")

    print("-" * 50)


def main():
    # Hero name input
    playName = input("First, what do they call you, hero: ")

    # Room dictionary
    rooms = {
        'the Edge of the Forest': {
            'West': "Sucrose's Grave",
            'East': 'the Old Stables',
            'North': 'the Great Stone of Sucrose'
        },

        "Sucrose's Grave": {
            'East': 'the Edge of the Forest',
            'item': 'the Armor of Rock Candy'
        },

        'the Old Stables': {
            'West': 'the Edge of the Forest',
            'item': 'Maple the Steed'
        },

        'the Great Stone of Sucrose': {
            'South': 'the Edge of the Forest',
            'West': 'the Candy Ruins',
            'East': 'the Sugar Plum Fountain',
            'North': 'the Convenient Entrance to the Volcano',
            'item': 'the Sword of Malic'
        },

        'the Candy Ruins': {
            'East': 'the Great Stone of Sucrose',
            'item': 'the Soul of the Hero'
        },

        'the Sugar Plum Fountain': {
            'West': 'the Great Stone of Sucrose',
            'item': 'the Totem of Cane'
        },

        'the Convenient Entrance to the Volcano': {
            'South': 'the Great Stone of Sucrose',
            'North': 'the Lava Cake Volcano',
            'item': 'a Flame Torch(TM)'
        },

        'the Lava Cake Volcano': {
            'South': 'the Convenient Entrance to the Volcano',
            'item': 'the Chocolate Bark Lindwyrm'
        }
    }

    currentRoom = 'the Edge of the Forest'
    inventory = []
    requiredItems = 6

    instructions(playName)

    # Gameplay loop
    while True:
        status(currentRoom, inventory, rooms)

        move = input("Enter your move: ").strip()

        # Movement handling
        if move.lower().startswith("go "):
            direction = move[3:].strip().title()

            if direction in rooms[currentRoom]:
                currentRoom = rooms[currentRoom][direction]
            else:
                print("You can't go that way!")

        # Item collection handling (FIXED)
        elif move.lower().startswith("get "):
            itemName = move[4:].strip()

            if 'item' in rooms[currentRoom]:
                roomItem = rooms[currentRoom]['item']

                if itemName.lower() == roomItem.lower():
                    inventory.append(roomItem)
                    print(f"{roomItem} added to inventory.")
                    del rooms[currentRoom]['item']
                else:
                    print("That item is not here.")
            else:
                print("There is nothing to get here.")

        else:
            print("Invalid command.")

        # LOSS condition
        if currentRoom == 'the Lava Cake Volcano' and len(inventory) < requiredItems:
            print(f"\nUh oh! You are still unprepared, {playName}!")
            print("The Chocolate Bark Lindwyrm devours you whole...")
            print("*CRUNCH!* *Crunch crunch...* GAME OVER!")
            break

        # WIN condition
        if currentRoom == 'the Lava Cake Volcano' and len(inventory) == requiredItems:
            print(f"\nWith all six sacred relics in hand you, {playName}, confront the Lindwyrm!")
            print("You slay the dragon with your sword!")
            print(f"Congratulations, {playName}! The realm of candy is saved!")
            break


if __name__ == "__main__":
    main()
    
    
    