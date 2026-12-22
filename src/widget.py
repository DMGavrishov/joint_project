from src.masks import get_mask_card_number, get_mask_account


def mask_account_card(info: str) -> str:
    """возвращает замаскированный номер карты или номер счета"""
    if "счет" in info.lower():  # если в принимаемом строке есть слово счет (если будет заглавными буквами-не важно)
        return f"Счет {get_mask_account(info)}"  # возвращает строку и маскированный счет (ссылка на него)
    else:
        last_space_index = info.rfind(
            " ")  # в принимаемой строке ищем последний пробел rfind(" ") после которого идет номер карты
        number = info[last_space_index + 1:]  # номер карты
        name = info[: last_space_index]  # любое название карты

        return f"{name} {get_mask_card_number(number)}"


#print(mask_account_card("Счет 73654108430135874305"))
#print(mask_account_card("Visa Platinum 7000792289606361"))
