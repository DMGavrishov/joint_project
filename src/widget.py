from src.masks import get_mask_card_number, get_mask_account


def mask_account_card(info: str) -> str:
    """возвращает замаскированный номер карты или номер счета"""







# Пример использования
if __name__ == "__main__":
    print(get_mask_card_number("Visa Platinum 7000792289606361"))
    print(get_mask_account("Счет 73654108430135874305"))
