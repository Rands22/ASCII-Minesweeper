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

def game():
    print("Welcome to minesweeper \n")

    gameRules = selectDifficulty()
    initializeGame(*gameRules)

game()