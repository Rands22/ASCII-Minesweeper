import minesweeper as ms
import time

def Game():
    difficultyKey = {
        "1" : ([9,9], 10),
        "2" : ([16,16], 40),
        "3" : ([24,20], 99)
    }

    print("Welcome to minesweeper \n")
    print("Select your difficulty: ")
    print("1. Easy - 9x9 Grid 10 Mines")
    print("2. Medium - 16x16 Grid 40 Mines")
    print("3. Hard - 24x20 Grid 99 Mines")
    print("Please use numbers 1, 2, 3. NO SPACES")
    difficulty = ""
    while difficulty not in ("1", "2", "3"):
        difficulty = input("")

    width = difficultyKey[difficulty][0][0]
    height = difficultyKey[difficulty][0][1]
    amt = difficultyKey[difficulty][1]
    board = [[ms.Tile("blank", y, x) for x in range(width)] for y in range(height)]
    ms.addMines(board, width, height, amt)
    ms.printBoard(board, width, height)
    print("")
    print("Enter a set of characters: AA for example would target the square labeled AA")
    print("Anyone wondering why I did this it's because 2 digit numbers messed up the neat order")
    print("To flag, add F to the beginning: Example FAA")
    print("Same thing to unflag")
    time.sleep(3)

    run = True 
    while run:
        flag = False
        print(" ")
        ms.printBoard(board,width,height)
        guess = input().upper()
        if len(guess) > 2:
            flag = True
            ms.checkTile(board, ord(guess[2])-65, ord(guess[1])-65,width,height, flag)
        else:
            ms.checkTile(board, ord(guess[1])-65, ord(guess[0])-65,width,height, flag)

Game()