# program with filter() map()  reduce()
 
from functools import reduce

chkeven= lambda num: num%2==0 

sq= lambda num : num*num

add=lambda num1,num2: num1+num2
    

def main():

    times=int(input("enter how many numbers you want to add in list :"))
    numlist=[]
    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)
    print(numlist)    

    fdata=list(filter(chkeven,numlist))
    print("data after filter is :",fdata)
    
    mdata=list(map(sq,fdata))
    print("data after map is :",mdata)

    rdata=reduce(add,mdata)    
    print("data after reduce is :",rdata)

    

if __name__ =="__main__":
    main()    