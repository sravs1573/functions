'''
while(1):
    card=input("Insert Card:").lower()
    if card=="c":
        print("WELCOME SRAVANI!............")
        password=int(input("Enter password:"))
        if password==123456:
            print("1.Balance Enquiry \n 2.Withdraw ")
            option=input("Choose the option:")
            if option=="1" or option=="Balance Enquiry":
                print("Your Account Balence is:100000")
            elif option=="2" or option=="Withdraw":
                amount=int(input("Enter amount to withdraw:"))
                if amount>100000:
                    print(" Insufficient Amount")
                else:
                    balance=100000-amount
                    print("Your Remaining Amount is:",balance)
                break
            else:
                print(" please enter valid options")
        else:
            print("Incorrect Password,please try again.")
    else:
        print(" Invalid Credentials,please try again ")
print("  Thank you...!  ")'''
