from functools import reduce

CheckEven = lambda No: (No % 2 == 0)

Increment = lambda No: (No + 1) 

Addition = lambda A,B: (A+B) 

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ",Data)

    FData = list(filter(CheckEven, Data))  #CheckEven() is not written cause () means call but here we are not calling it just telling it to go to that function

    print("Data after filter : ",FData)

    MData = list(map(Increment, FData))

    print("Data after map : ",MData)   #3,5,7

    RData = reduce(Addition, MData)     # 0+3 ,3+5 , 8+7=15, --> code works like this 

    print("Data after reduce :",RData)

if __name__ == "__main__":
    main()