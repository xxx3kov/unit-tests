documents = [
    {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
    {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
    {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"},
    {"type": "driver license", "number": "5455 028765", "name": "Василий Иванов"},
]

directories = {"1": ["2207 876234", "11-2", "5455 028765"], "2": ["10006"], "3": []}


def get_name(doc_number):
    for doc in documents:
        if doc_number == doc["number"]:
            return doc.get("name")
    return "Документ не найден"


def get_directory(doc_number):
    for key, value in directories.items():
        if doc_number in value:
            return key
    return "Полки с таким документом не найдено"


def add(document_type, number, name, shelf_number):
    new_doc = {"type": document_type, "number": number, "name": name}
    documents.append(new_doc)
    if shelf_number not in directories:
        directories[str(shelf_number)] = []
    directories[str(shelf_number)].append(number)
    return "Добавлено успешно"


# if __name__ == '__main__':
#     print(get_name("10006"))
#     print(get_directory("11-2"))
#     print(get_name("101"))
#     add('international passport', '311 020203', 'Александр Пушкин', 3)
#     print(get_directory("311 020203"))
#     print(get_name("311 020203"))
#     print(get_directory("311 020204"))


def discriminant(a, b, c):
    """
    функция для нахождения дискриминанта
    """
    D = b**2 - 4 * a * c
    return D


def solution(a, b, c):
    """
    функция для нахождения корней уравнения
    """
    d = discriminant(a, b, c)
    if d < 0:
        return "корней нет"
    elif d == 0:
        return -(b / (2 * a))
    else:
        x1 = (-b + (d) ** 0.5) / (2 * a)
        x2 = (-b - (d) ** 0.5) / (2 * a)
        return x1, x2


# if __name__ == '__main__':
#     solution(1, 8, 15)
#     solution(1, -13, 12)
#     solution(-4, 28, -49)
#     solution(1, 1, 1)


def vote(votes):
    res = {}
    for el in votes:
        res[el] = res.get(el, 0) + 1
    return max(res, key=res.get)


# if __name__ == '__main__':
#     print(vote([1,1,1,2,3]))
#     print(vote([1,2,3,2,2]))
