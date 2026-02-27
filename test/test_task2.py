import pytest
from src.task2 import YandexDisk, TOKEN


@pytest.fixture
def ya_client():
    return YandexDisk(TOKEN)


@pytest.fixture
def temp_folder(ya_client):
    path = "test_folder"
    ya_client.delete_folder(path)
    yield path
    ya_client.delete_folder(path)


def test_create_success(ya_client, temp_folder):
    assert ya_client.create_folder(temp_folder) == 201
    assert ya_client.info_folder(temp_folder) == 200


def test_create_duplicate(ya_client, temp_folder):
    ya_client.create_folder(temp_folder)
    assert ya_client.create_folder(temp_folder) == 409


def test_authorization():
    assert YandexDisk("123123123").create_folder('test') == 401
