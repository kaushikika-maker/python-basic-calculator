#basic calculator 

n=int(input("enter only positive number"))
if(n<0):
    print("please enter positive number")
    exit()

print("choices:\n 1:Addition\n 2:Subtraction\n 3:Multiplication\n 4:Division\n 5:Remainder")

choice=int(input("enter your choice"))
if(choice==1):
    result=0
elif(choice==2):
    result=int(input("enter number"))
elif(choice==3):
    result=1
elif(choice==4):
    result=int(input("enter number"))
elif(choice==5):
    result=int(input("enter number"))
else:
    print("Invalid choice")
    exit()
valid=True

for i in range(n if choice==1 or choice==3 else n-1):
    num=int(input("enter number"))
    if(choice==1):
        result+=num
        
    elif(choice==2):
        result-=num
        
    elif(choice==3):
        result*=num
        
    elif(choice==4):
        if(num==0):
            print("cannot divide by 0")
            valid=False
            break
        else:
            result/=num
            
    elif(choice==5):
        if(num==0):
            print("cannot divide by 0")
            valid=False
            break
        else:
            result%=num
if(valid):
    print("result= ",result)
