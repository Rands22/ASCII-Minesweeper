from random import sample
from collections import deque
from enum import Enum

class TileStates(Enum):
    REVEALED = 0
    HIDDEN = 1
    FLAGGED = 2

class TileTypes(Enum):
    BLANK = 0
    NUMBER = 1
    MINE = 2

class Tile:
    def __init__(self, tileType: TileTypes, y:int, x:int):
        self.state = TileStates.HIDDEN
        self.tileType = tileType
        self.value = 0
        self.x = x
        self.y = y

    def __repr__(self):
        return f"{self.value, self.tileType, self.state}"

    def render(self):
        if self.state == TileStates.FLAGGED:
            result = '[ P ]'
        elif self.state == TileStates.HIDDEN:
            result = f'[{chr(self.x+1+64)} {chr(self.y+1+64)}]'
        else:
            if self.tileType == TileTypes.MINE:
                result = '[ X ]'
            elif self.tileType == TileTypes.BLANK:
                result = '[---]'
            elif self.tileType == TileTypes.NUMBER:
                result = f'[ {self.value} ]'
            else:
                result = 'ERROR'
        return result

class GameManager:
    def __init__(self, width:int, height:int):
        self.board = [[Tile(TileTypes.BLANK, y, x) for x in range(width)] for y in range(height)]
        self.width = width
        self.height = height

    def printBoard(self):
        for y in range(self.height):
            for x in range(self.width):
                print(self.board[y][x], end = "")
            print()

    def verifyMineCount(self, amt: int):
        return self.width * self.height >= amt

    def addMines(self, amt: int):

        if self.verifyMineCount(amt):
            xMineCords: list[int] = sample(range(0, self.width-1), amt)
            yMineCords : list[int] = sample(range(0, self.height-1), amt)

            for yCord, xCord in yMineCords, xMineCords:
                self.board[yCord][xCord].tileType = TileTypes.MINE
                # for x in range(max(0, xCord-1), min(self.width, xCord+2)):
                #     for y in range(max(0, yCord-1), min(self.height, yCord+2)):
                #         tile: Tile = self.board[y][x]
                #         if tile.tileType != TileTypes.MINE:
                #             tile.tileType = TileTypes.NUMBER
                #             tile.value += 1

    def floodFill(self, tile: Tile):
        tile.state = TileStates.HIDDEN if tile.state != TileStates.HIDDEN else tile.state
        visit: deque[tuple[int, int]] = deque()
        visit.append((tile.y, tile.x))
        directions: list[tuple[int, int]] = [(1,-1), (-1,-1), (-1,1),(1,1),(0,-1), (0,1), (-1,0), (1,0)]

        while visit:
            y, x = visit.popleft()  

            for yIdx, xIdx in directions:
                yIdx += y
                xIdx += x

                if xIdx < self.width and xIdx >= 0 and yIdx < self.height and yIdx >= 0:
                    currentTile: Tile = self.board[yIdx][xIdx]
                    if currentTile.state == TileStates.HIDDEN and currentTile.tileType != TileTypes.MINE:
                        currentTile.state = TileStates.REVEALED
                        if currentTile.tileType == TileTypes.BLANK:
                            visit.append((yIdx, xIdx))

    def checkTile(self, yCord:int, xCord:int):
        tile: Tile = self.board[yCord][xCord]
        if tile.tileType != TileTypes.MINE and tile.state != TileStates.HIDDEN:
            tile.state = TileStates.REVEALED
            if tile.tileType == TileTypes.BLANK:
                self.floodFill(tile)

        elif tile.tileType == TileTypes.MINE:
            self.revealEntireBoard()
            self.printBoard()
            print("You clicked a mine!")
            print("GAME OVER!")


    def revealEntireBoard(self):
        for row in self.board:
            for col in row:
                col.state = TileStates.REVEALED
