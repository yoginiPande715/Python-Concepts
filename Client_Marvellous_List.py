import Marvellous_List  

def main():
    Data=[]   # or you can use this :-list()

    size=int(input("Enter no of elements:"))

    print("Please enter the elements :")

    for i in range(size):
        no=int(input())
        Data.append(no)

    ans=Marvellous_List.Summation(Data)
    
    print("Summation is:" , ans)

    
if __name__=="__main__":
    main()