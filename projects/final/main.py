
#Michelle Najera
#Dec 10,2026
#FINAL- Extend Your Character Generator Battle Simulator
import csv 
filename = "projects/final/shrek_characters.csv"
import random

def main():
    while True:
        menu()
        menu_option =input("Choose a Comand (1-6): ")
        if menu_option == "1":
            print()
            character = create_character()
        elif menu_option == "2":
            print()
            list_characters(filename)

        elif menu_option == "3":
            print()
            search_character()
        elif menu_option == "4":
            print()
            delete_character(filename)
        elif menu_option == "5":
            print()
            battle()
        elif menu_option == "6":
            print()
            print("Thank you for playing 💕")
            print()
            break
        else:
            print()
            print("sorry invalid answer please try again ☺️")
            print()   

def menu():
    print("""
    ================================
            SHREK BATTLE ARENA
    ================================
    1. Create a Character
    2. List Characters
    3. Search for a Character
    4. Delete a Character
    5. Enter the Battle Arena
    6. Exit
    """)

def create_character():
    while True:
        print("= "*20)
        print(" "*8,"Create a Character")
        print("= "*20)
        print()
      #chosing character name
        name= input("Enter your name:")
        print()
        print("Hello,",name,"so nice to meet you!")
        print()
        #chosing character role
        print("""Choose your role:
    1. Hero
    2. Enemy""")
        role_choice = input("Answer (1 or 2): ").strip()

        if role_choice == "1":
          role = "Hero"
        elif role_choice == "2":
          role = "Enemy"
        else:
          print("Invalid choice, defaulting to Hero!")
          role = "Hero"
        print()
        print("Lets see your stats!")
        hp = random.randint(70, 100)
        strength = random.randint(5, 10)
        magic_level = random.randint(3, 10)
        speed = random.randint(1, 10)
        defense = random.randint(3, 9)
        print("- "*20)
        print("Your Role:           ",role)
        print("Your Health:         ",hp)
        print("Your Strangth:       ",strength)
        print("Your Majic:          ",magic_level)
        print("Your Speed:          ",speed)
        print("Your Defense:        ",defense)
        print("- "*20)
          #saving character deatails to cvs
        character = [name,role, hp, strength, magic_level, speed, defense]
        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(character)

        #making new character
        print("Would you like to create a new charater? (Y/N)")
        new_charater= input ("Answer:")
        if new_charater.upper() == "Y":
            continue
        elif new_charater.upper() == "N":
            break
        else:
            print("Invalid answer please try again!")


    with open(filename, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            character.append(row)

    return character

def list_characters(filename):
    print("= "*30)
    print(" "*8,"View All Characters")
    print("= "*30)
   #getting information from cvs
    with open(filename, "r") as file:
        reader = csv.reader(file)
        header = next(reader, None) 
        if header: #title for character stats
            print()
            print(
            f"{header[0]:<15} | {header[1]:<5} | {header[2]:<5} | {header[3]:<5} |"
            f" {header[4]:<5} | {header[5]:<5} | {header[5]:<5}")
        
        for row in reader:
            if row: #actual character stats
                print("-" * 70) 
                print(
            f"{row[0]:<15} | {row[1]:<5} | {row[2]:<5} | {row[3]:<9} |"
            f" {row[4]:<5} | {row[5]:<5} | {row[5]:<5}") 

    print()

def search_character():
    print("= "*30)
    print("Search for a Character")
    print("= "*30)
    print("Please enter the name of the character you want to see")
    name_entered= input("Answer:")
    print("Place holder")
    #if name_entered== "Shrek":
    # elif name_entered== "Doneky":
    # elif name_entered== "Lord Farquaad":
    # elif name_entered== "Fairy Godmother":  
   

def delete_character(filename):
    print("= "*30)
    print("Delete a Character")
    print("= "*30)

    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        header = next(reader, None)
        character = [row for row in reader if row]

    if not character:
        print("No characters found.")
        return
    # display names 
    for char in character:
        print("-", char[0])

    print()
    character_doomed = input("What character would you like to remove? ").strip()

    updated_characters = []
    deleted = False

    for char in character:
        if not deleted and char[0].lower() == character_doomed.lower():
            deleted = True
        else:
            updated_characters.append(char)

    if not deleted:
        print(character_doomed, "was not found.")

    else:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(updated_characters)

        print(character_doomed, "was deleted.")


def battle():
    print("= " * 30)
    print(" " * 14, "⚔️ SHREK BATTLE ARENA ⚔️")
    print("= " * 30)
    print()

    character = []
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if row:
                character.append(row)

    # puting them in the teams
    heroes = []
    enemies = []
    for char in character:
        if char[1].lower() == "hero":
            heroes.append(char)
        elif char[1].lower() == "enemy":
            enemies.append(char)

    if len(heroes) == 0 or len(enemies) == 0:
        print("You need at least 1 Hero and 1 Enemy in your CSV file to battle!")
        return
#
    print("How would you like to choose the fighters?")
    print("1. Pick my Hero and Enemy")
    print("2. Random Hero vs. Random Enemy")
    match_choice = input("Answer (1 or 2): ").strip()
    print()

    if match_choice == "1":
        print("--------- HEROES ---------")
        num = 1
        for h in heroes:
            print(f"{num}. {h[0]} (HP: {h[2]} | STR: {h[3]} | MAG: {h[4]} | SPD: {h[5]} | DEF: {h[6]})")
            num += 1
        print()

        h_pick = int(input("Pick your Hero number: ")) 
        if h_pick < 0 or h_pick >= len(heroes):
            print("Invalid Hero number.")
            return

        print("\n--------- ENEMIES ---------")
        num = 1
        for e in enemies:
            print(f"{num}. {e[0]} (HP: {e[2]} | STR: {e[3]} | MAG: {e[4]} | SPD: {e[5]} | DEF: {e[6]})")
            num += 1
        print()

        e_pick = int(input("Pick an Enemy number: ")) - 1
        if e_pick < 0 or e_pick >= len(enemies):
            print("Invalid Enemy number.")
            return

        hero = heroes[h_pick]
        enemy = enemies[e_pick]

    elif match_choice == "2":
        hero = random.choice(heroes)
        enemy = random.choice(enemies)
        print("Random fighters selected!")
    else:
        print("Invalid choice.\n")
        return

 
    h_name = hero[0]
    h_max_hp = int(hero[2])
    h_hp = int(hero[2])
    h_str = int(hero[3])
    h_mag = int(hero[4])
    h_spd = int(hero[5])
    h_def = int(hero[6])
    h_wins = int(hero[7])
    h_losses = int(hero[8])

    e_name = enemy[0]
    e_max_hp = int(enemy[2])
    e_hp = int(enemy[2])
    e_str = int(enemy[3])
    e_mag = int(enemy[4])
    e_spd = int(enemy[5])
    e_def = int(enemy[6])
    e_wins = int(enemy[7])
    e_losses = int(enemy[8])

    #  control the battle or auto-battle?
    print(f"\nMATCHUP: {h_name} (Hero) VS. {e_name} (Enemy)\n")
    print("How would you like to battle?")
    print(f"1. Control {h_name} myself (Not Available)")
    print("2. Auto-battle")
    mode = input("Answer (1 or 2): ").strip()
    print()

    if mode == "1":
        print("Sorry, manual battle is not available right now!\n")
        return
    elif mode != "2":
        print("Invalid choice.\n")
        return

    #  who goes first= speed
    if e_spd > h_spd:
        turn = "enemy"
        print(f"{e_name} is faster and goes first!")
    else:
        turn = "hero"
        print(f"{h_name} is faster and goes first!")

    print("-" * 50)

    # (Auto-Battle)
    while h_hp > 0 and e_hp > 0:
        print(f"\n{h_name} HP: {h_hp}/{h_max_hp}   |   {e_name} HP: {e_hp}/{e_max_hp}")

        # --- HERO'S TURN ---
        if turn == "hero":
            print(f"\n---------{h_name}'s Turn---------")
            action = random.choice(["1", "2", "3"])

            if action == "1":
                hit = random.randint(h_str, h_str * 3) - random.randint(0, e_def)
                if hit < 2:
                    hit = 2
                e_hp = e_hp - hit
                if e_hp < 0:
                    e_hp = 0
                print(f"{h_name} strikes {e_name} for {hit} damage!")

            elif action == "2":
                hit = random.randint(h_mag, h_mag * 3)
                e_hp = e_hp - hit
                if e_hp < 0:
                    e_hp = 0
                print(f"{h_name} uses magic on {e_name} for {hit} damage!")

            elif action == "3":
                heal = random.randint(10, 20)
                h_hp = h_hp + heal
                if h_hp > h_max_hp:
                    h_hp = h_max_hp
                print(f"{h_name} heals for {heal} HP!")

            turn = "enemy"

        #  ENEMY'S TURN 
        else:
            print(f"\n---------{e_name}'s Turn---------")
            action = random.choice(["1", "2", "3"])

            if action == "1":
                hit = random.randint(e_str, e_str * 3) - random.randint(0, h_def)
                if hit < 2:
                    hit = 2
                h_hp = h_hp - hit
                if h_hp < 0:
                    h_hp = 0
                print(f"{e_name} strikes {h_name} for {hit} damage!")

            elif action == "2":
                hit = random.randint(e_mag, e_mag * 3)
                h_hp = h_hp - hit
                if h_hp < 0:
                    h_hp = 0
                print(f"{e_name} uses magic on {h_name} for {hit} damage!")

            elif action == "3":
                heal = random.randint(10, 20)
                e_hp = e_hp + heal
                if e_hp > e_max_hp:
                    e_hp = e_max_hp
                print(f"{e_name} heals for {heal} HP!")

            turn = "hero"

    # 5. Battle Results
    print("\n" + "=" * 50)
    if h_hp > 0:
        print(f"WINNER: {h_name} defeated {e_name}!")
        h_wins += 1
        e_losses += 1
    else:
        print(f"WINNER: {e_name} defeated {h_name}!")
        e_wins += 1
        h_losses += 1
    print("=" * 50 + "\n")

    # 6. Update CSV
    for row in character:
        if row[0] == h_name and row[1].lower() == "hero":
            row[2] = h_max_hp
            row[3] = h_str
            row[4] = h_mag
            row[5] = h_spd
            row[6] = h_def
            row[7] = h_wins
            row[8] = h_losses
        elif row[0] == e_name and row[1].lower() == "enemy":
            row[2] = e_max_hp
            row[3] = e_str
            row[4] = e_mag
            row[5] = e_spd
            row[6] = e_def
            row[7] = e_wins
            row[8] = e_losses

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if header:
            writer.writerow(header)
        writer.writerows(character)




if __name__ == "__main__":
    main()
