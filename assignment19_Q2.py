# lambda function which return mult

sq=lambda no1,no2 : no1*no2

def main():
    no1=int(input("enter the number 1 :"))
    no2=int(input("enter the number 2 :"))

    ret=sq(no1,no2)
    print(f" multiplication of {no1} and {no2} is {ret}")

if __name__ =="__main__":
    main()    