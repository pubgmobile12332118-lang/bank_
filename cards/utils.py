import re


def format_card(raw_card):
    numbers = re.sub(r'\D', '', raw_card)
    return " ".join([numbers[i:i+4] for i in range(0, 16, 4)])


def format_phone(raw_phone):
    if not raw_phone:
        return ""

    numbers = re.sub(r'\D', '', raw_phone)

    if len(numbers) >= 9:
        return f"{numbers[-9:-7]} {numbers[-7:-4]} {numbers[-4:-2]} {numbers[-2:]}"
    return numbers


def card_mask(card_number):
    clean = re.sub(r'\D', '', card_number)
    return f"**** **** **** {clean[-4:]}"


def phone_mask(phone):
    clean = re.sub(r'\D', '', phone)
    return f"*** *** {clean[-2:]}"


def prepare_message(card_number, balance, lang="UZ"):
    return f"Sizning kartangiz {card_mask(card_number)} aktiv va foydalanishga {balance} UZS mavjud!"


def send_message(message, chat_id=12345):
    print(f"Sending to {chat_id}: {message}")
