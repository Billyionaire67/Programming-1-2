name = input("What's your name, traveler? ")
has_flashlight = False
found_key = False

print("Welcome, " + name + "! You are standing in a dark forest.")
choice1 = input("Do you want to LOOK around or WALK forward? (look/walk): ")

if choice1 == "look":
    print("You found a FLASHLIGHT!")
    has_flashlight = True
elif choice1 == "walk":
    print("You keep walking, but it's very dark...")
else:
    print("You stand still. The forest feels spooky...")

choice2 = input("You see a small cabin. Do you want to ENTER it? (yes/no): ")

if choice2 == "yes":
    print("Inside the cabin, you find a KEY!")
    found_key = True
else:
    print("You stay outside. You hear wolves howling in the distance.")

choice3 = input("A locked gate blocks your way. Do you want to CLIMB it? (yes/no): ")

if found_key or choice3 == "yes":
    print("You made it past the gate!")
else:
    print("You are stuck at the gate...")

if has_flashlight and found_key:
    print("Because you have both the flashlight AND the key, you find a hidden treasure chest! 🎉")
elif has_flashlight:
    print("You have the flashlight but no key... You safely find your way out of the forest.")
elif found_key:
    print("You have the key but no flashlight... You trip in the dark but escape eventually.")
else:
    print("You have nothing... You get lost in the forest until morning. ")


