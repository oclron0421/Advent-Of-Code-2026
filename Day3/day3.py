from pathlib import Path


def getMap(filename):
    forestMap = []
    with open(filename, "r") as file:
        for line in file:
            row = []
            for char in line.rstrip("\n"):
                row.append(char)
            forestMap.append(row)
    return forestMap


def getAllHash(Map):
    allHash = []
    for i, row in enumerate(Map):
        for j, char in enumerate(row):
            if char == ".":
                continue
            elif char == "#":
                allHash.append((i, j))
    return allHash


def findSquares(hashCoordList, Map):
    squareList = []  # topleft, bottomright, topright, bottomleft
    for hash in hashCoordList:
        # find the diagonal hash
        offset = 0
        while hash[0] + offset < len(Map) and hash[1] + offset < len(Map[0]):
            offset += 1
            diagonalSquare = None
            if Map[hash[0] + offset][hash[1] + offset] == "#":
                diagonalSquare = (hash[0] + offset, hash[1] + offset)
                break
            else:
                continue
        # after finding or not finding the diagonal square
        if diagonalSquare != None:
            # exists a diagonal square, find the other 2 corners if its pound or not
            if (
                Map[hash[0] + offset][hash[1]] == "#"
                and Map[hash[0][hash[1] + offset] == "#"]
            ):
                squareList.append(
                    [
                        (hash[0], hash[1]),  # top left
                        (hash[0] + offset, hash[1] + offset),  # bottom right
                        (hash[0], hash[1] + offset),  # top right
                        (hash[0] + offset, hash[1]),  # bottom left
                    ]
                )
    return len(squareList)


def main():
    input_path = Path(__file__).parent / "input.txt"
    forestMap = getMap(input_path)
    print(forestMap)
    hashCoords = getAllHash(forestMap)
    print(findSquares(hashCoords, forestMap))


if __name__ == "__main__":
    main()
