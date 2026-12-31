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

class GameState(Enum):
    WIN = 0
    LOSS = 1
    RUNNING = 2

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
            xIncrease = 65
            yIncrease = 65
            if self.x > 26:
                xIncrease = 72
            if self.y > 26:
                yIncrease = 72
            result = f'[{chr(self.y+yIncrease)} {chr(self.x+xIncrease)}]'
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
        self.state = GameState.RUNNING

    def printBoard(self):
        for y in range(self.height):
            for x in range(self.width):
                tile = self.board[y][x]
                print(tile.render(), end = "")
            print()

    def verifyMineCount(self, amt: int):
        return self.width * self.height > amt and amt >0

    def getSurroundingTiles(self, tile: Tile, filterTypes: list[TileTypes]):
        tiles: list[Tile] = []
        directions: list[tuple[int, int]] = [(1,-1), (-1,-1), (-1,1),(1,1),(0,-1), (0,1), (-1,0), (1,0)]

        for vectorY, vectorX in directions:
            y = vectorY + tile.y
            x = vectorX + tile.x
            if x < self.width and x >= 0 and y < self.height and y >= 0:
                currTile = self.board[y][x]
                if currTile.tileType in filterTypes:
                    tiles.append(currTile)

        return tiles
                
    def addMines(self, amt: int):
        if not self.verifyMineCount(amt):
            raise ValueError("Hey invalid mine count!")

        coordinates = [(y, x) for y in range(self.height) for x in range(self.width)]
        mineLocations = sample(coordinates, amt)

        for yCoord, xCoord in mineLocations:
            mineTile = self.board[yCoord][xCoord]
            mineTile.tileType = TileTypes.MINE

            surroundingTiles = self.getSurroundingTiles(mineTile, [TileTypes.BLANK, TileTypes.NUMBER])

            for st in surroundingTiles:
                st.tileType = TileTypes.NUMBER
                st.value += 1

    def floodFill(self, tile: Tile):
        tile.state = TileStates.REVEALED
        visit: deque[tuple[int, int]] = deque()
        visit.append((tile.y, tile.x))

        while visit:
            y, x = visit.popleft()  

            tiles = self.getSurroundingTiles(self.board[y][x], [TileTypes.BLANK, TileTypes.NUMBER])
            for currentTile in tiles:
                if currentTile.state in [TileStates.HIDDEN, TileStates.FLAGGED]:
                    currentTile.state = TileStates.REVEALED
                    if currentTile.tileType == TileTypes.BLANK:
                        visit.append((currentTile.y, currentTile.x))

    def checkTile(self, yCoord:int, xCoord:int, flag: bool):
        tile: Tile = self.board[yCoord][xCoord]
        if flag and tile.state != TileStates.REVEALED:
            if tile.state == TileStates.FLAGGED:
                tile.state = TileStates.HIDDEN
            else:
                tile.state = TileStates.FLAGGED
        elif tile.tileType != TileTypes.MINE and tile.state == TileStates.HIDDEN:
            tile.state = TileStates.REVEALED
            if tile.tileType == TileTypes.BLANK:
                self.floodFill(tile)

        elif tile.tileType == TileTypes.MINE:
            if tile.state != TileStates.FLAGGED:
                self.revealEntireBoard()
                self.printBoard()
                self.state = GameState.LOSS
                print("You clicked a mine!")
                print("GAME OVER!")

    def revealEntireBoard(self):
        for row in self.board:
            for col in row:
                col.state = TileStates.REVEALED

    def checkWin(self):
        if self.state == GameState.RUNNING:
            for row in self.board:
                for tile in row:
                    if tile.state in (TileStates.HIDDEN, TileStates.FLAGGED) and tile.tileType in (TileTypes.NUMBER, TileTypes.BLANK):
                        return False

            return True
