a=int(input("Enter your age: "))
if (a<18):
    print("You are a minor.")
elif (a>=18 and a<65):
    print("You are an adult.")
elif (a>=65):
    print("You are a senior citizen.")
elif(a==0):
    print("You are not born yet.")
else:
    print("Invalid age entered.")
    