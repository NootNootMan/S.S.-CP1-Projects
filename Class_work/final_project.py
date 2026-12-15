import random 
print("You got taken by granny, and now you have to escape.")
print("You can escape through the main door or the car but you will need some specific items!")
print("Go to different rooms and search for items to help you on the journey. GOOD LUCK!")


def setupGame(rooms):
    requiredItems = ["Car Battery", "Spark Plug", "Keycard", "Gun Part", "Gun Part", "Gun Part"]
    roomNames = list(rooms.keys())
    
    for item in requiredItems:
        chosenRoom = random.choice(roomNames)
        rooms[chosenRoom].append(item)
        
    randomItems = ["Bandage", "Medkit", "Energy Drink", "Blow Dart", "Meat"]
    for room in rooms:
        targetCount = random.randint(2, 4)
        while len(rooms[room]) < targetCount:
            newItem = random.choice(randomItems)
            rooms[room].append(newItem)
    return rooms



def updateSpeed(inventory, itemWeights, speedBoost):
    totalWeight = 0
    for item in inventory:
        if item in itemWeights:
            totalWeight += itemWeights[item]
        else:
            totalWeight += 1
           
    playerSpeed = 10 - (totalWeight / 2) + speedBoost
    if playerSpeed < 2:
        playerSpeed = 2
    return playerSpeed


def searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed):
    itemsHere = rooms[currentRoom]
   
    if len(itemsHere) == 0:
        print("This room is empty. BALLRIGHT")
        return rooms, inventory, gunParts, playerSpeed


    print("Items in room:", itemsHere)
   
    for item in list(itemsHere):
        if item == "Vase Key" and vaseBroken == False:
            print("Shoot the vase too!")
        elif len(inventory) < 3:
            inventory.append(item)
            rooms[currentRoom].remove(item)
            print("Picked up:", item)
            if item == "Gun Part":
                gunParts += 1
            playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
        else:
            print("Your bag is full!")
           
    return rooms, inventory, gunParts, playerSpeed


def checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns):
    if stunTurns > 0:
        stunTurns -= 1
        print("Granny is still knocked out!")
        return rooms, playerHealth, grannyChance, encounters, stunTurns


    chance = grannyChance
    if currentRoom == "Granny Bedroom":
        chance += 15


    roll = random.randint(1, 100)
    if roll <= chance:
        encounters += 1
        grannyChance = 15
        print("GRANNY FOUND YOU!")
       
        if encounters == 10:
            rooms[currentRoom].append("Ritual Book")
            print("Granny dropped a Ritual Book on the floor!")


        action = input("Choose: Run, Hide, or Shoot: ").lower()
       
        if action == "run":
            if playerSpeed < grannySpeed:
                playerHealth -= grannyDamage
                print("Too slow! Granny hit you!")
            else:
                print("You outran Granny!")
               
        elif action == "hide":
            hideRoll = random.randint(1, 100)
            if hideRoll > 67:
                playerHealth -= grannyDamage
                print("Granny found your hiding spot and hit you!")
            else:
                print("You hid safely!")
               
        elif action == "shoot":
            if "Shotgun" in inventory:
                stunTurns = 4
                print("BOOM! Granny is stunned for 4 turns!")
            elif "Blow Dart" in inventory:
                stunTurns = 2
                print("Hit! Granny is stunned for 2 turns!")
            else:
                playerHealth -= grannyDamage
                print("No weapon! Granny hit you!")
               
    return rooms, playerHealth, grannyChance, encounters, stunTurns


def dropItem(currentRoom, rooms, inventory, itemWeights, speedBoost, playerSpeed, grannyChance, playerHealth, grannySpeed, grannyDamage, encounters, stunTurns):
    if len(inventory) == 0:
        print("You got nothing!")
        return rooms, inventory, playerSpeed, grannyChance, playerHealth, encounters, stunTurns


    print("Your bag:", inventory)
    choice = input("Which item do you want to drop? ")
   
    for item in inventory:
        if item.lower() == choice.lower():
            inventory.remove(item)
            rooms[currentRoom].append(item)
            print("You dropped", item)
            playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
            grannyChance += 20
            rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(
                currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns
            )
            return rooms, inventory, playerSpeed, grannyChance, playerHealth, encounters, stunTurns
           
    print("You don't have that item.")
    return rooms, inventory, playerSpeed, grannyChance, playerHealth, encounters, stunTurns


def useItem(inventory, playerHealth, speedBoost, itemWeights, playerSpeed):
    print("Your bag:", inventory)
    choice = input("Which item do you want to use? ").lower()
   
    if choice == "bandage" and "Bandage" in inventory:
        playerHealth += 25
        if playerHealth > 100:
            playerHealth = 100
        inventory.remove("Bandage")
        print("Used Bandage! +25 Health.")
       
    elif choice == "medkit" and "Medkit" in inventory:
        playerHealth = 100
        inventory.remove("Medkit")
        print("Used Medkit! Health is 100.")
       
    elif choice == "energy drink" and "Energy Drink" in inventory:
        speedBoost += 3
        inventory.remove("Energy Drink")
        print("Drank Energy Drink! +3 Speed.")
       
    else:
        print("You can't use that lol.")
       
    playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
    return inventory, playerHealth, speedBoost, playerSpeed


def bossFight(bossName, bossHealth, bossDamage, playerHealth, playerDamage, inventory, speedBoost, itemWeights, playerSpeed, rooms, stunTurns, grannySpeed, grannyDamage):
    print("\n BOSS FIGHT:", bossName, )
   
    while bossHealth > 0 and playerHealth > 0:
        print("Your Health:", playerHealth, "|", bossName, "Health:", bossHealth)
        choice = input("Choose: Attack or Use Item: ").lower()
       
        if choice == "attack":
            bossHealth -= playerDamage
            print("You hit", bossName, "for", playerDamage, "damage!")
        elif choice == "use item":
            inventory, playerHealth, speedBoost, playerSpeed = useItem(inventory, playerHealth, speedBoost, itemWeights, playerSpeed)
           
        if bossHealth > 0:
            playerHealth -= bossDamage
            print(bossName, "hit you for", bossDamage, "damage!")


    if playerHealth > 0:
        print("You beat", bossName + "!")
        if bossName == "Granny":
            rooms["Attic"].append("Master Key")
            stunTurns = 3
            grannySpeed += 2
            grannyDamage += 10
            print("Granny dropped the Master Key in the Attic!")
        elif bossName == "Tim":
            playerHealth += 30
            playerDamage += 10
            speedBoost += 2
            playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
            print("Turning to spiderman. Buffed.")
    return playerHealth, playerDamage, inventory, speedBoost, playerSpeed, rooms, stunTurns, grannySpeed, grannyDamage





playerHealth = 100
playerSpeed = 10
playerDamage = random.randint(12,16)
speedBoost = 0


inventory = []
itemWeights = {
    "Shotgun": 5, "Car Battery": 4, "Medkit": 2, "Gun Part": 2,
    "Blow Dart": 2, "Spark Plug": 2, "Bolts": 2, "Meat": 2, "Ritual Book": 2
}


grannyHealth = 100
grannySpeed = 8
grannyDamage = random.randint(23, 26)
grannyChance = 15
encounters = 0
stunTurns = 0

timDefeated = False
grannyDefeated = False

currentFloor = "Middle"
currentRoom = "Starter Bedroom"


gunParts = 0
carParts = 0
doorLocks = 0
vaseBroken = False
gameWon = False


rooms = {
    "Starter Bedroom": ["Bandage"],
    "Bathroom": ["Upper Key"],
    "Granny Bedroom": ["Essence Smell"],
    "Kitchen": ["Meat"],
    "Living Room": ["Vase Key"],
    "Workshop": ["Screwdriver", "Bolts"],
    "Garage": [],
    "Spider Room": [],
    "Attic": []
}


rooms = setupGame(rooms)
playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)


while playerHealth > 0 and gameWon == False:

    print("Floor:", currentFloor, "| Room:", currentRoom)
    print("Health:", playerHealth, "| Speed:", playerSpeed, "| Damage:", playerDamage)
    print("Inventory:", inventory)


    choice = input("Choose: Explore Room(1), Drop Item(2), or Use Item(3): ").lower()


    if choice == "2":
        rooms, inventory, playerSpeed, grannyChance, playerHealth, encounters, stunTurns = dropItem(currentRoom, rooms, inventory, itemWeights, speedBoost, playerSpeed, grannyChance, playerHealth, grannySpeed, grannyDamage, encounters, stunTurns)
       
    elif choice == "3":
        inventory, playerHealth, speedBoost, playerSpeed = useItem(inventory, playerHealth, speedBoost, itemWeights, playerSpeed)
       
    elif choice == "1":
        if currentFloor == "Middle":
            if currentRoom == "Starter Bedroom":
                move = input("Choose: Search, Bathroom, or Granny Bedroom: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "bathroom":
                    currentRoom = "Bathroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "granny bedroom":
                    currentRoom = "Granny Bedroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)

            elif currentRoom == "Bathroom":
                move = input("Choose: Search, Starter Bedroom, Living Room, or Top Floor: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "starter bedroom":
                    currentRoom = "Starter Bedroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "living room":
                    currentFloor = "Bottom"
                    currentRoom = "Living Room"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "top floor":
                    if "Upper Key" in inventory:
                        currentFloor = "Top"
                        currentRoom = "Spider Room"
                        rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                    else:
                        print("You need the Upper Key!")


            elif currentRoom == "Granny Bedroom":
                move = input("Choose: Search, Starter Bedroom, Kitchen, Top Floor, or Bookshelf: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "starter bedroom":
                    currentRoom = "Starter Bedroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "kitchen":
                    currentFloor = "Bottom"
                    currentRoom = "Kitchen"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "top floor":
                    if "Upper Key" in inventory:
                        currentFloor = "Top"
                        currentRoom = "Attic"
                        rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                    else:
                        print("You need the Upper Key!")
                elif move == "bookshelf":
                    if encounters >= 20 and "Ritual Book" in inventory:
                        playerHealth += 50
                        speedBoost += 5
                        playerDamage += 20
                        inventory.remove("Ritual Book")
                        playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
                        print("Ritual complete! Stats boosted!")
                    else:
                        print("Nothing happened.")


        elif currentFloor == "Bottom":
            if currentRoom == "Living Room":
                move = input("Choose: Search, Shoot Vase, Kitchen, Bathroom, or Front Door: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "shoot vase":
                    if "Shotgun" in inventory or "Blow Dart" in inventory:
                        vaseBroken = True
                        print("You broke the vase!")
                    else:
                        print("You need a Shotgun or Blow Dart!")
                elif move == "kitchen":
                    currentRoom = "Kitchen"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "bathroom":
                    currentFloor = "Middle"
                    currentRoom = "Bathroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "front door":
                    if "Master Key" in inventory:
                        inventory.remove("Master Key")
                        doorLocks += 1
                        print("Unlocked Master Key lock!")
                    if "Keycard" in inventory:
                        inventory.remove("Keycard")
                        doorLocks += 1
                        print("Unlocked Keycard lock!")
                    playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
                    if doorLocks == 2:
                        print("Door Ending Win!")
                        gameWon = True
                        break


            elif currentRoom == "Kitchen":
                move = input("Choose: Search, Living Room, Garage, or Granny Bedroom: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "living room":
                    currentRoom = "Living Room"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "garage":
                    currentRoom = "Garage"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "granny bedroom":
                    currentFloor = "Middle"
                    currentRoom = "Granny Bedroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)


            elif currentRoom == "Garage":
                move = input("Choose: Search, Build Shotgun, Fix Car, or Kitchen: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "build shotgun":
                    if gunParts >= 3 and len(inventory) < 3:
                        gunParts = 0
                        inventory.append("Shotgun")
                        playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
                        print("You built the Shotgun!")
                    else:
                        print("Need 3 Gun Parts and space in your bag!")
                elif move == "fix car":
                    needed = ["Car Battery", "Spark Plug", "Screwdriver", "Bolts", "Vase Key"]
                    for part in needed:
                        if part in inventory:
                            inventory.remove(part)
                            carParts += 1
                            print("Added", part, "to the car!")
                    playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
                    if carParts == 5:
                        print("Car Ending Win!")
                        gameWon = True
                        break
                elif move == "kitchen":
                    currentRoom = "Kitchen"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)


        elif currentFloor == "Top":
            if currentRoom == "Spider Room":
                move = input("Choose: Fight Tim, Workshop, or Bathroom: ").lower()
                if move == "fight tim":
                    if timDefeated:
                        print("You already defeated Tim! You ain't getting max buffed.")
                    elif "Meat" in inventory:
                        inventory.remove("Meat")
                        playerSpeed = updateSpeed(inventory, itemWeights, speedBoost)
                        playerHealth, playerDamage, inventory, speedBoost, playerSpeed, rooms, stunTurns, grannySpeed, grannyDamage = bossFight("Tim", 60, 15, playerHealth, playerDamage, inventory, speedBoost, itemWeights, playerSpeed, rooms, stunTurns, grannySpeed, grannyDamage)
                        if playerHealth > 0:
                            timDefeated = True
                    else:
                        print("You need Meat to lure Tim out!")


                elif move == "workshop":
                    currentRoom = "Workshop"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "bathroom":
                    currentFloor = "Middle"
                    currentRoom = "Bathroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)


            elif currentRoom == "Workshop":
                move = input("Choose: Search, Spider Room, or Attic: ").lower()
                if move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "spider room":
                    currentRoom = "Spider Room"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "attic":
                    currentRoom = "Attic"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)


            elif currentRoom == "Attic":
                move = input("Choose: Fight Granny, Search, Workshop, or Granny Bedroom: ").lower()
                if move == "fight granny":
                    if grannyDefeated:
                        print("You already defeated Granny! You tryna ultra buff granny?!")
                    elif "Essence Smell" in inventory:
                        inventory.remove("Essence Smell") 
                        playerHealth, playerDamage, inventory, speedBoost, playerSpeed, rooms, stunTurns, grannySpeed, grannyDamage = bossFight("Granny", grannyHealth, grannyDamage, playerHealth, playerDamage, inventory, speedBoost, itemWeights, playerSpeed, rooms, stunTurns, grannySpeed, grannyDamage)
                        if playerHealth > 0:
                            grannyDefeated = True
                    else:
                        print("You need Essence Smell!")


                elif move == "search":
                    rooms, inventory, gunParts, playerSpeed = searchRoom(currentRoom, rooms, inventory, gunParts, vaseBroken, itemWeights, speedBoost, playerSpeed)
                elif move == "workshop":
                    currentRoom = "Workshop"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)
                elif move == "granny bedroom":
                    currentFloor = "Middle"
                    currentRoom = "Granny Bedroom"
                    rooms, playerHealth, grannyChance, encounters, stunTurns = checkGranny(currentRoom, rooms, inventory, playerHealth, playerSpeed, grannySpeed, grannyDamage, grannyChance, encounters, stunTurns)


if playerHealth <= 0:
    print("GAME OVER! GG")

playAgain = input("\nDo you want to play again? (yes/no): ").lower()
    if playAgain != "yes":
        print("Thanks for playing!")
        break

