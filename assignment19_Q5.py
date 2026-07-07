# program with filter() map()  reduce()
 
from functools import reduce

def chkprime(num):
    freq=0
    for i in range(1,num+1):
        if num%i==0:
            freq=freq+1
    if freq==2:
        return num        

mult_2= lambda num : num*2

def maxnum(num1,num2):
    if num1>num2:
        return num1
    else:
        return num2

    

def main():

    times=int(input("enter how many numbers you want to add in list :"))
    numlist=[]
    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)
    print(numlist)    

    fdata=list(filter(chkprime,numlist))
    print("data after filter is :",fdata)
    
    mdata=list(map(mult_2,fdata))
    print("data after map is :",mdata)

    rdata=reduce(max,mdata)    
    print("data after reduce is :",rdata)

    

if __name__ =="__main__":
    main()    