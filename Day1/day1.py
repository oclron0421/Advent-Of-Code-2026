from pathlib import Path 

def numList(filename):
    nums = []
    with open(filename, "r") as file: 
        for line in file: 
            nums.append(line.strip())
    return nums

def getNumCounts(numList):
    numCounts={}
    for num in numList: 
        if(num not in numCounts):
            numCounts[num]=1
        elif(num in numCounts): 
            numCounts[num]+=1
    return numCounts

def getHighestProduct(numCounts):
    firstNum=secondNum=thirdNum=None 
    for num in numCounts: 
         if firstNum==None or numCounts[num]>numCounts[firstNum]: 
            thirdNum=secondNum
            secondNum=firstNum 
            firstNum=num
         elif secondNum == None or numCounts[num]>numCounts[secondNum]: 
            thirdNum=secondNum 
            secondNum=num
         elif thirdNum == None or numCounts[num]>numCounts[thirdNum]: 
             thirdNum=num
        
    return int(firstNum)*int(secondNum)*int(thirdNum)

def getLowestProduct(numCounts):
    firstNum=secondNum=thirdNum=None 
    for num in numCounts: 
        if firstNum==None or numCounts[num]<numCounts[firstNum]:
            thirdNum=secondNum 
            secondNum=firstNum 
            firstNum=num 
        elif secondNum==None or numCounts[num]<numCounts[secondNum]:
            thirdNum=secondNum
            secondNum=num 
        elif thirdNum==None or numCounts[num]<numCounts[thirdNum]:
            thirdNum=num
    return int(firstNum)*int(secondNum)*int(thirdNum)
    

def main():
    # code goes here 
    input_path = Path(__file__).parent / "input.txt"
    nums = numList(input_path)
    numCounts=getNumCounts(nums)
    print(getHighestProduct(numCounts))
    print(getLowestProduct(numCounts))

    

if __name__=="__main__": 
    main()