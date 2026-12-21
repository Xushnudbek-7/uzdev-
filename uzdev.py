import re

OPERATOR_CODES = {
    "33", "50", "55", "77", "88",
    "90", "91", "93", "94", "95",
    "97", "98", "99"
}


def normalize_phone(number):
    digits = re.sub(r"\D", "", number)

    if len(digits) == 9:
        digits = "998" + digits

    if len(digits) != 12 or not digits.startswith("998"):
        raise ValueError("O'zbekiston telefon raqami noto'g'ri")

    operator_code = digits[3:5]

    if operator_code not in OPERATOR_CODES:
        raise ValueError("Operator kodi noto'g'ri")

    return "+" + digits


if __name__ == "__main__":
    phone = input("Telefon raqamini kiriting: ")

    try:
        print("Natija:", normalize_phone(phone))
    except ValueError as error:
        print("Xato:", error)
