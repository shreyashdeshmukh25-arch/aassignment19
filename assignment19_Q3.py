# program with filter() map()  reduce()
 
from functools import reduce

def numchk(num):
    if num>=70 and num<=90 :
        return num 

inc_10= lambda num : num+10

mult=lambda num1,num2: num1*num2
    

def main():

    times=int(input("enter how many numbers you want to add in list :"))
    numlist=[]
    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)
    print(numlist)    

    fdata=list(filter(numchk,numlist))
    print("data after filter is :",fdata)
    
    mdata=list(map(inc_10,fdata))
    print("data after map is :",mdata)

    rdata=reduce(mult,mdata)    
    print("data after reduce is :",rdata)

    

if __name__ =="__main__":
    main()    