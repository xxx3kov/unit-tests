import pytest
from src.task1 import get_name, get_directory, add, discriminant, solution, vote


def test_get_name_success():
    assert get_name("10006") == "Аристарх Павлов"


def test_none_get_name():
    assert get_name("3") == "Документ не найден"
    assert get_name("") == "Документ не найден"


def test_get_directory_success():
    assert get_directory("2207 876234") == "1"


def test_none_get_directory():
    assert get_directory("123123") == "Полки с таким документом не найдено"


def test_add_success():
    assert add("international passport", "9999", "Tretyakov", 3) == "Добавлено успешно"
    assert get_name("9999") == "Tretyakov"


@pytest.mark.parametrize(
    "a, b, c, expected",
    [
        (1, 8, 15, 4),
        (1, 1, 1, -3),
        (1, 4, 4, 0),
        (2, 5, 2, 9),
    ],
)
def test_discriminant(a, b, c, expected):
    assert discriminant(a, b, c) == expected


@pytest.mark.parametrize(
    "a, b, c, expected",
    [
        (1, 8, 15, (-3, -5)),
        (1, 1, 1, "корней нет"),
        (1, 4, 4, -2),
        (2, 5, 2, (-0.5, -2)),
    ],
)
def test_solution(a, b, c, expected):
    assert solution(a, b, c) == expected


@pytest.mark.parametrize(
    "votes, expected", [([1, 1, 1, 2, 3], 1), ([42], 42), ([1, 1, 2, 2], 1)]
)
def test_vote(votes, expected):
    assert vote(votes) == expected
