import random
import smtplib

amount=10000
print("welcom to ATM")
print("press 1 for deposite\npress 2 for withdrwal\npress 3 for check")
choice=int(input())
if choice==1:
    purpose="deposite"
elif choice==2:
    purpose="withdrawal"
elif choice==3:
    purpose="check balance"
else:
    purpose="invalid choice"   
    exit()     
    
# User se email input
user_email = input("enter your email:")

# OTP generate (6 digit)
otp = random.randint(100000,999999)

# Sender details
sender_email = "sonuindain205@gmail.com" 
sender_passowd = "fulz ojmh beyr ewby"  #gmail app password

# Email message 
message = f"Suject: OTP Verication\n\nYour OTP is:{otp}"

# Email send
server = smtplib.SMTP("smpt.gmail.com", 587)
server.startt1s()
server.login(sender_email, sender_passowd)
server.sendmail(sender_email, user_email,message)
server.quit()

print("OTP sent successfully to your email")

# OTP verify
user_otp = int(input("enter OTP:"))

if user_otp == otp:
    if choice==1:
        print("enter amount to deposite")
        deposit_amount=int(input())
        amount+=deposit_amount
        print("your balance is:",amount)
    elif choice==2:
        print("enter amount to withdraw")
        withdrow_amount=int(input())
        if withdrow_amount<=amount:
           amount-=withdrow_amount
           print("your balance is:", amount) 
        else:
            print("insufficient balance") 
    elif choice==3:
        print("your balance is:", amount) 
else:
    print("invalid OTP")                 