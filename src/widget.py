def mask_account_card(info: str) -> str:
    """принимает номер карты или счета"""

    """возвращает замаскированный номер карты или счета"""


    parts = info.rsplit(" ", 1)
    name, number = parts[0], parts[1]
    if name.startswith("счет") or name.startswith("счёт"):








# Пример использования
if __name__ == "__main__":
    print(get_mask_card_number("Visa Platinum 7000792289606361"))
    print(get_mask_account("Счет 73654108430135874305"))
