import re

def normalize_phone(number):
    digits = re.sub(r"\D", "", number)

    if len(digits) == 9:
        digits = "998" + digits

    if len(digits) != 12 or not digits.startswith("998"):
        raise ValueError("Invalid Uzbekistan phone number")

    return "+" + digits


if __name__ == "__main__":
    phone = input("Telefon raqamini kiriting: ")

    try:
        print("Natija:", normalize_phone(phone))
    except ValueError as error:
        print("Xato:", error)
