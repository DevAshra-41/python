print("subscription-1 - free")
print("\nsubscription-2 [membership ₹100] \nAllow to add quantity")
print("\nsubscription-3 [membership ₹200] \nAllow to add quantity and also add another product")
print("\nsubscription-4 [membership ₹999] \nAllow to add quantity and also add or remove product")

pro=int(input("\nselect the subscription number : "))

if pro==1:
    name=input("Enter the product name : ")
    price=int(input("Enter the price : "))

    print("\nproduct = ",name)
    print("Price = ",price)

elif pro==2 :
    name=input("Enter the product name : ")
    price=int(input("Enter the price : "))
    qun=int(input("Enter the quantity : "))

    print("\nProduct = ",name)
    print("Price = ",price*qun)

elif pro==3:
    name=input("Enter the product name : ")
    price=int(input("Enter the price : "))
    qun=int(input("Enter the quantity : "))

    print("\nProduct = ",name)
    print("Price = ",price*qun)

elif pro==4:

    pr=int(input("how many product want to purchase : "))
    flag=1
    while True:
        if(pr>flag):
         name=input("Enter the product name : ")
         price=int(input("Enter the price : "))
         qun=int(input("Enter the quantity : "))
         flag=flag+1
         break 

    print("\nProduct = ",name)
    print("Price = ",price*qun)

else:
    print("you've selected wrong subscription!! please reselect subscription")