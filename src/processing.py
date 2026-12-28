from typing import Any


def filter_by_state(transactions: list[dict[str, Any]], state: str = "EXECUTED") -> list[dict[str, Any]]:
    """
        Фильтрует список словарей по значению ключа 'state'.

    принимает:
        transactions: список словарей с данными о транзакциях.
        state: значение ключа 'state' для фильтрации.
        По умолчанию 'EXECUTED'.

    возвращает:
            Новый список словарей, у которых ключ 'state' соответствует указанному значению.
    """
    return [transaction for transaction in transactions if transaction.get("state") == state]


transactions = [
    {"id": 414288290, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
]

# 'EXECUTED'
# print(filter_by_state(transactions))


# 'CANCELED'
# print(filter_by_state(transactions, "CANCELED"))


def sort_by_date(data: list[dict[str, Any]], descending: bool = True) -> list[dict[str, Any]]:
    """
    Принимает список словарей и сортирует его по полю 'date'.

    data - список словарей
    descending - порядок сортировки (по умолчанию — убывание)
    возврат - новый отсортированный список
    """
    return sorted(data, key=lambda item: item["date"], reverse=descending)


# Проверка sort_by_date

data = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
]

# print(sort_by_date(data))

# print(sort_by_date(data, descending=False))
