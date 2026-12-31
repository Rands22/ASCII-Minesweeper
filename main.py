import minesweeper as ms

def selectDifficulty():
    print("Select your difficulty: ")
    print("1. Easy - 9x9 Grid 10 Mines")
    print("2. Medium - 16x16 Grid 40 Mines")
    print("3. Hard - 24x20 Grid 99 Mines")
    print("Please use numbers 1, 2, 3. NO SPACES")

    difficulties = {
        "1": {"width": 9, "height": 9, "mines": 10},
        "2": {"width": 16, "height": 16, "mines": 40},
        "3": {"width": 24, "height": 20, "mines": 99}
    }
    difficulty = ""
    while difficulty not in ("1", "2", "3"):
        difficulty = input("")

    setting = difficulties[difficulty]
    width = setting["width"]
    height = setting["height"]
    mineCount = setting["mines"]

    return width, height, mineCount

def initializeGame(width: int, height: int, mineCount:int):
    gameManager = ms.GameManager(width, height)
    gameManager.addMines(mineCount)

    return gameManager

def printInstructions():

    print("")
    print("Enter a set of characters: AA for example would target the square labeled AA")
    print("Anyone wondering why I did this it's because 2 digit numbers messed up the neat order")
    print("To flag, add F to the beginning: Example FAA")
    print("Same thing to unflag")
    print("Type QUIT to quit the game :)")
    input("Press enter to continue")

def game():
    running = True
    while running:
        print("Welcome to minesweeper \n")

        gameRules = selectDifficulty()
        gameManager = initializeGame(*gameRules)
        printInstructions()

        while gameManager.state == ms.GameState.RUNNING:
            gameManager.printBoard()
            print("") 
            userInput = input().upper()
            inputLength = len(userInput)
            flagMode = False

            if userInput == "QUIT":
                running = False
            if inputLength > 3: 
                print("ERROR: User input must be less than 4 characters")
            elif inputLength < 2:
                print("ERROR: User input must be 2 characters or greater")
            else:
                if inputLength == 3:
                    if userInput[0] == "F":
                        flagMode = True
                    else:
                        print("ERROR: User input must be 2 characters, when flagging be sure to start with F")
                if flagMode:
                    coord1 = ord(userInput[1]) -65
                    coord2 = ord(userInput[2]) -65
                else:
                    coord1 = ord(userInput[0]) -65
                    coord2 = ord(userInput[1]) -65

                gameManager.checkTile(coord1, coord2, flagMode)

            if gameManager.checkWin():
                gameManager.state = ms.GameState.WIN

            if gameManager.state == ms.GameState.WIN:
                print("CONGRATS! You won! (Extra cool cuz this project extra sucks! If only I could decorate the terminal...)")
                gameManager.revealEntireBoard()
                gameManager.printBoard()

game()