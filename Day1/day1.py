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

def getProduct(numCounts):
    nums=list(numCounts)
    firstNum=secondNum=thirdNum=None 
    print(numCounts)
    for num in numCounts: 
         print([firstNum,secondNum, thirdNum])
         if firstNum==None or numCounts[num]>numCounts[firstNum]: 
            thirdNum=secondNum
            secondNum=firstNum 
            firstNum=num
         elif secondNum == None or numCounts[num]>numCounts[secondNum]: 
            print("this condition is invoked")
            thirdNum=secondNum 
            secondNum=num
         elif thirdNum == None or numCounts[num]>numCounts[thirdNum]: 
             thirdNum=num
        
    return int(firstNum)*int(secondNum)*int(thirdNum)

def main():
    # code goes here 
    nums=numList(r"C:\Code Projects\AOC2026\Day1\input.txt")
    numCounts=getNumCounts(nums)
    print(getProduct(numCounts))

    

if __name__=="__main__": 
    main()