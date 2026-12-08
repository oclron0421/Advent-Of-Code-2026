from pathlib import Path

colourPos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def getRobotProgram(filename):
    robotProgram = []
    with open(filename, "r") as file:
        while True:
            char = file.read(1)

            if not char:
                break
            robotProgram.append(char)
    return robotProgram


def isBehind(wayPoint, robotPos):
    if wayPoint - robotPos < 0:
        return True
    elif wayPoint - robotPos > 0:
        return False


def getDistance(previousPos):
    distanceList = ["r", "o", "y", "g", "b", "v"]
    distanceList.sort(
        key=lambda colour: stepsTook(colourPos[colour], previousPos)[0], reverse=True
    )
    return distanceList


def constructNewProgram(oldRobotProgram):
    # initialise new program
    previousPos = 0
    newProgram = []
    while oldRobotProgram:
        finderList = getDistance(previousPos)
        for colour in finderList:
            if colour in oldRobotProgram:
                newProgram.append(colour)
                oldRobotProgram.remove(colour)
                previousPos = colourPos[colour]
                break

    return newProgram


def stepsTook(wayPoint, robotPos):
    stepsTaken = 0
    if robotPos == wayPoint:
        stepsTaken += 6
        robotPos = wayPoint
    elif robotPos != wayPoint:
        if isBehind(wayPoint, robotPos):
            stepsTaken += 6 - robotPos  # finish traversing through the current cycle
            robotPos = 0
            stepsTaken += wayPoint - robotPos
            robotPos = wayPoint
        elif not isBehind(wayPoint, robotPos):
            stepsTaken += wayPoint - robotPos
            robotPos = wayPoint
    return [stepsTaken, robotPos]


def robotTraverse(robotProgram):
    count = 0
    robotPos = 0  # initialise the robot position
    for wayPoint in robotProgram:
        wpIndex = colourPos.get(wayPoint)
        stepsTaken = stepsTook(wpIndex, robotPos)[0]
        robotPos = stepsTook(wpIndex, robotPos)[1]
        count += stepsTaken
    return count


def main():
    input_path = Path(__file__).parent / "input.txt"
    robotProgram = getRobotProgram(input_path)
    print("part 1: ", robotTraverse(robotProgram))
    newRobotProgram = constructNewProgram(robotProgram)
    print("part 2: ", robotTraverse(newRobotProgram))


if __name__ == "__main__":
    main()
