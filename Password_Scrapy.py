import secrets
import random
import string

random_number = random.randint(1, 100)
# print(random_number)


while True:
    guess = int(input("Your guess: "))
    if guess < random_number:
        print("it's larger")
    elif guess >random_number :
        print("it's lower")
    else:
         print("that's right!")
         break
    



user_pass = input("enter your password: ")
safe= False

if not len(user_pass)>8 :
    print("your password must have at least 8 chars")
elif not any (i.isdigit() for i in user_pass):
    print("it must have atleast one digit")
elif not any (i in list('!@#$%^&*()?":{}|_') for i in user_pass):
    print("it must have atleast one special character")
elif not any (i in list(chr(i) for i in range(97, 123)) for i in user_pass):
    print("it has no lowercase letters")
elif not any (i in list(chr(i) for i in range(65, 90)) for i in user_pass):
    print("it has no uppercase letters")
else:
    safe = True
    print("it's safe")

alphabet = string.ascii_letters + string.digits + '!@#$%^&*()_+{}|":?><'
if not safe:
    user_pass = ''.join(secrets.choice(alphabet) for i in range(20))
    print(user_pass)



from scapy.all import *

# Capture 20 packets
packets = sniff(count=20)

# Print packet list
print("\n===== PACKET LIST =====")

for i, packet in enumerate(packets, 1):
    print(f"Packet {i}: {packet.summary()}")
