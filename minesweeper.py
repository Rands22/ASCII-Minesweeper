from random import randint
from collections import deque
import sys

class Tile:
    def __init__(self, type, y, x):
        self.revealed = False
        self.tileType = type
        self.value = 0
        self.x = x
        self.y = y
        self.flagged = False

    def __repr__(self):
        if self.flagged:
            result = '[ P ]'
        elif not self.revealed:
            result = f'[{chr(self.x+1+64)} {chr(self.y+1+64)}]'
        else:
            if self.tileType == "mine":
                result = '[ X ]'
            elif self.tileType == "blank":
                result = '[---]'
            elif self.tileType == "number":
                result = f'[ {self.value} ]'
            else:
                result = 'ERROR'
        return result

def printBoard(board, width, height):
    for y in range(height):
        for x in range(width):
            print(board[y][x], end = "")
        print()

def addMines(board, width, height, amt):
    mineLocations = set()

    while len(mineLocations) < amt:
        xCord = randint(0, width-1)
        yCord = randint(0, height-1)
        mineLocations.add((yCord, xCord))

    for yCord, xCord in mineLocations:
        board[yCord][xCord].tileType = 'mine'
        for x in range(max(0, xCord-1), min(width, xCord+2)):
            for y in range(max(0, yCord-1), min(height, yCord+2)):
                tile = board[y][x]
                if tile.tileType != 'mine':
                    tile.tileType = 'number'
                    tile.value += 1

def checkTile(board, yCord, xCord, width, height, flag):
    tile = board[yCord][xCord]
    if flag:
        tile.flagged = not tile.flagged
    elif tile.tileType in ("blank", "number") and not tile.revealed:
        tile.revealed = True
        if tile.tileType == "blank":
            floodFill(board, yCord, xCord, width, height)

    elif tile.tileType == "mine":
        revealEntireBoard(board)
        printBoard(board, width, height)
        print("You clicked a mine!")
        print("GAME OVER!")
        
        sys.exit()

def floodFill(board, yCord, xCord, width, height):
    visit = deque()
    visit.append((yCord, xCord))

    while visit:
        y, x = visit.popleft()

        directions = [[1,-1], [-1,-1], [-1,1],(1,1),(0,-1), (0,1), (-1,0), (1,0)]

        for yIdx, xIdx in directions:
            yIdx += y
            xIdx += x

            if xIdx < width and xIdx >= 0 and yIdx < height and yIdx >= 0:
                currentTile = board[yIdx][xIdx]
                if not currentTile.revealed and currentTile.tileType != "mine" and not currentTile.flagged:
                    currentTile.revealed = True
                    if currentTile.tileType == "blank":
                        visit.append((yIdx, xIdx))

def revealEntireBoard(board):
    for x in board:
        for y in x:
            y.revealed = True
            y.flagged = False
