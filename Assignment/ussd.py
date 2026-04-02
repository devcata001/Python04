print("Welcome to DataTopUp Service")
print("1. Buy Data")
print("2. Check Balance")

choice1 = input("Enter option: ")

if choice1 == "1":
    print("\nSelect Data Plan:")
    print("1. 500MB - ₦500")
    print("2. 1GB   - ₦1000")
    print("3. 2GB   - ₦1500")
    
    choice2 = input("Enter option: ")
    
    if choice2 == "1":
        print("\nPayment Method:")
        print("1. Wallet")
        print("2. Card")
        choice3 = input("Enter option: ")
        
        if choice3 == "1":
            print("500MB will be loaded from your wallet. Thank you!")
        elif choice3 == "2":
            print("500MB will be charged to your card. Thank you!")
        else:
            print("Invalid option. Transaction canceled.")
    
    elif choice2 == "2":
        print("\nPayment Method:")
        print("1. Wallet")
        print("2. Card")
        choice3 = input("Enter option: ")
        
        if choice3 == "1":
            print("1GB will be loaded from your wallet. Thank you!")
        elif choice3 == "2":
            print("1GB will be charged to your card. Thank you!")
        else:
            print("Invalid option. Transaction canceled.")
    
    elif choice2 == "3":
        print("\nPayment Method:")
        print("1. Wallet")
        print("2. Card")
        choice3 = input("Enter option: ")
        
        if choice3 == "1":
            print("2GB will be loaded from your wallet. Thank you!")
        elif choice3 == "2":
            print("2GB will be charged to your card. Thank you!")
        else:
            print("Invalid option. Transaction canceled.")
    
    else:
        print("Invalid data plan option.")
        
elif choice1 == "2":
    print("Your balance is ₦10,000")
else:
    print("Invalid option.")