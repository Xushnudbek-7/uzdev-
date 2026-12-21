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


def format_phone(number):
    digits = normalize_phone(number)[1:]
    return f"+{digits[:3]} {digits[3:5]} {digits[5:8]} {digits[8:10]} {digits[10:12]}"


def get_operator_code(number):
    digits = normalize_phone(number)[1:]
    return digits[3:5]


if __name__ == "__main__":
    phone = input("Telefon raqamini kiriting: ")

    try:
        print("Standart format:", normalize_phone(phone))
        print("Chiroyli format:", format_phone(phone))
        print("Operator kodi:", get_operator_code(phone))
    except ValueError as error:
        print("Xato:", error)
