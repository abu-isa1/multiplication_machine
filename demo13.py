while True:
    user= int(input("Enter a number: "))


    for i in range(1, 13):
        print(f"{user} * {i} = {user*i}")
   
    choice= input("Show another? (y/n): ")
    if choice=="y":
        continue
    elif choice=="n":
        print ("Goodbye!")
        break
    else:
        print("Invalid Input")
       