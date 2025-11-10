from debitcard.functions import ask_name, ask_dob, ask_pin, ask_company, ask_contactless, ask_colour
import datetime
import random
import sys
from termcolor import colored, cprint

Fname = ask_name("Please enter your first name: ")
Sname = ask_name("Please enter your second name: ")
dob, DOB = ask_dob("Enter your date of birth (DD/MM/YYYY): ")
Pin = ask_pin("Please enter your desired 4 digit PIN: ")
Company = ask_company("Please choose VISA or Mastercard as your card provider (Optional leave blank if no choice): ")
Contactless = ask_contactless("Please choose contactless or not contactless (Optional leave blank if no choice): ")
Colour = ask_colour("Please choose your desired colour (Optional leave blank for White):")

today = datetime.date.today()
age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
if age > 30:
    print("You are not allowed to create a debit card, you are too old.")
    sys.exit()

ExpiryDate = f"{dob.day}/{dob.month}/{dob.year + 30}"
Initials = f"{Fname[0].upper()}{Sname[0].upper()}"
CardNumber = random.randint(1000000000000000, 9999999999999999)

details = (
    f"\nHere are your final card details:\n"
    f"Initials: {Initials}\n"
    f"Expiry Date: {ExpiryDate}\n"
    f"Card Number: {CardNumber}\n"
    f"Company: {Company.upper()}\n"
    f"Contactless: {Contactless.upper()}\n"
    f"Colour: {Colour.title()}"
)

colour_map = {
    "black":"black",
    "red":"red",
    "green":"green",
    "yellow":"yellow",
    "blue":"blue",
    "magenta":"magenta",
    "cyan":"cyan",
    "white":"white",
    "light grey":"light_grey",
    "dark grey":"dark_grey", 
    "light red":"light_red",
    "light green":"light_green",
    "light yellow":"light_yellow",
    "light blue":"light_blue", 
    "light magenta":"light_magenta",
    "light cyan":"light_cyan"
}
textcolour = colour_map.get(Colour.lower(),Colour.lower())
if textcolour == "white":
    try:
        print(colored(details, textcolour, "on_black"))
    except:
        print(details)
else:
    try:
        print(colored(details, textcolour))
    except:
        print(details)
#Question 1: Abstraction has removed unecessary information to reduce the overall context into the very basic problems and requirements to make the problem easier to solve
#Question 2: Card holder signature This validates the card making it useable each debit card will now be outputted with a valid signature
Signature = input("Please sign the card: ")
print(f"The signature on the card will be {Signature}")
#Question 3: one challenge i faced was moving functions into a seperate file i had no functions so instead made them into validating inputs.
#Question 4: I showed this program to my friend he said its flawless and said theres no improvement he could give me.
EncryptedPIN = int(Pin) + 1111

Access = input("Would you like to access your card? Y/N ")
if Access.upper() == "Y":
    PinInput = int(input("Please enter your pin: "))
    Decrypt = EncryptedPIN - 1111
    if PinInput == Decrypt:
        print("Access Granted")
    else:
        print("Access denied")
        sys.exit()
else:
    sys.exit()