# Write a program which accepts two numbers and prints addition, substraction , multiplication and division 

def Addition(No1,No2):
    Result = 0
    Result = No1+No2
    return Result 
def Substraction(No1,No2):
    Result = 0
    Result = Result = No1-No2
    return Result
def Multiplication(No1,No2):
    Result = 0
    Result = No1*No2
    return Result
def Division(No1,No2):
    Result = 0
    Result = No1/No2
    return Result

def main():
    value1 = int(input("Enter First Num : "))
    value2= int(input("Enter Second Num : "))
    

    sum = Addition(value1,value2)
    sub = Substraction(value1,value2)
    mul = Multiplication(value1,value2)
    div = Division(value1,value2)

    print("Addition is : ",sum)
    
    print("Substraction is : ",sub)
    print("Multiplication is : ",mul)
    print("Division is : ",div)

if __name__== "__main__":
    main() 

 
