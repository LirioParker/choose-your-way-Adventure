print("=============================================")
print("Welcome to the choose your way adventure game")
print("=============================================")

is_playing = True

name = input("Enter your name: ")
print(f"Hello {name}, Welcome to the adventure!")

if is_playing:
    print("================================================================")
    print("You wake up in an unfamiliar clearing, surrounded by tall trees that block the sunlight.")
    print("A light mist covers the ground, and you feel that something strange is happening.")
    print("================================================================")
    print("In front of you, there are three paths:")
    print("1. A narrow moss-covered path leading to the left, which looks quiet.")
    print("2. A sparkling river to the right, with crystal-clear water flowing fast.")
    print("3. A stone trail straight ahead, lined with ancient trees and distant mysterious chants")

    way = int(input("What do you choose? (1, 2, 3): "))

    if way == 1:
        print("You walk carefully on the slippery ground. Suddenly, you hear a whisper coming from the trees.")
        choice = input("Do you follow the sound? (yes/no): ").lower()
        if choice == "yes":
            print("You follow the whisper and find a hidden fairy who gives you a magical amulet! You feel stronger now. Adventure continues...")
        else:
            print("You ignore the whisper and continue walking. Suddenly, you find a treasure chest! You open it and find gold coins. Adventure continues...")

    elif way == 2:
        print("You walk towards the sparkling river. The water looks inviting and you feel thirsty.")
        choice = input("Do you dive into the river to grab a shiny object? (yes/no): ").lower()
        if choice == "yes":
            print("You dive into the river and grab a glowing pearl. Suddenly, a friendly river spirit appears and guides you safely downstream. Adventure continues...")
        else:
            print("You follow the river upstream. After a while, you discover a small village hidden in the forest. The villagers welcome you warmly. Adventure continues...")

    elif way == 3:
        print("You follow the stone trail straight ahead and find an ancient temple covered in vines.")
        choice = input("Do you enter the temple? (yes/no): ").lower()
        if choice == "yes":
            print("Inside the temple, you discover a room filled with ancient scrolls and powerful artifacts. You feel enlightened. Adventure continues...")
        else:
            print("You walk around the temple and find a secret garden with rare magical plants. You collect some herbs for future use. Adventure continues...")

    else:
        print("Invalid choice. The forest seems to get darker as you hesitate...")

print("=============================================")
print("Thank you for playing the Choose Your Way Adventure!")
print("=============================================")
