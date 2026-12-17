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


def getAllHash(forestMap):
    allHash = []
    for i, row in enumerate(forestMap):
        for j, char in enumerate(row):
            if char == ".":
                continue
            elif char == "#":
                allHash.append((i, j))
    return allHash


def main():
    input_path = Path(__file__).parent / "input.txt"
    forestMap = getMap(input_path)
    print(forestMap)
    print(getAllHash(forestMap))


if __name__ == "__main__":
    main()
