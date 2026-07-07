# lambda function which return pow of 2

sq=lambda no : no*no

def main():
    no=int(input("enter the number :"))
    ret=sq(no)
    print(f" power of  two is {ret}")

if __name__ =="__main__":
    main()    