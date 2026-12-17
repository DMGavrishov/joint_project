def get_mask_card_number(card_number: str) -> str:
    """
    Возвращает маску номера карты в формате XXXX XX** **** XXXX.

    :param card_number: номер карты (строка из 16 цифр)
    :return: замаскированный номер карты
    """
    card_number = str(card_number).replace(" ", "")

    if len(card_number) != 16:
        raise ValueError("Номер карты должен содержать 16 цифр")

    if not card_number.isdigit():
        raise ValueError("Номер карты должен содержать 16 цифр")

    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"




def get_mask_account(account: str) -> str:
    """Возвращает маску номера счёта в формате **XXXX."""
    return f"**{account[-4:]}"



# Пример использования
if __name__ == "__main__":
    print(get_mask_card_number("7000792289606361"))
    print(get_mask_account("73654108430135874305"))
