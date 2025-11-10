import datetime
def ask_name(prompt):
    while True:
        name = input(prompt).strip()
        if name.isalpha():
            return name
        else:
            print("Please use alphabetic characters only (A–Z).")

def ask_dob(prompt):
    while True:
        dob_str = input(prompt).strip()
        try:
            day, month, year = map(int, dob_str.split("/"))
            dob = datetime.date(year, month, day)
            return dob, dob_str
        except ValueError:
            print("Please enter a valid date in the format DD/MM/YYYY.")

def ask_pin(prompt):
    while True:
        pin = input(prompt).strip()
        if pin.isdigit() and len(pin) == 4:
            return pin
        else:
            print("PIN must be exactly 4 digits (numbers only).")

def ask_company(prompt):
    while True:
        company = input(prompt).strip().lower()
        if company in ("visa", "mastercard", ""):
            if company == "":
                return "visa"
            return company
        else:
            print("Please choose only 'VISA' or 'MASTERCARD' (or leave blank for VISA).")

def ask_contactless(prompt):
    while True:
        contactless = input(prompt).strip().lower()
        if contactless in ("yes", "no", ""):
            if contactless == "":
                return "yes"
            return contactless
        else:
            print("Please enter only 'yes' or 'no' (or leave blank for yes).")
            
def ask_colour(prompt):
    colours = [
        "black", "red", "green", "yellow", "blue", "magenta", "cyan", "white",
        "light grey", "dark grey", "light red", "light green", "light yellow",
        "light blue", "light magenta", "light cyan"
    ]
    print("\nAvailable colours:")
    for c in colours:
        print(f"- {c.title()}")

    while True:
        colour = input(prompt).strip().lower()
        if colour == "":
            return "white"
        elif colour in colours:
            return colour
        else:
            print("Invalid colour. Please choose from the list above.")