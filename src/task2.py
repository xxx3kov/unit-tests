import os
import requests
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("YA_TOKEN")


class YandexDisk:
    def __init__(self, token):
        self.url = "https://cloud-api.yandex.net/v1/disk/resources"
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"OAuth {token}"})

    def create_folder(self, path):
        response = self.session.put(self.url, params={"path": path})
        return response.status_code

    def info_folder(self, path):
        response = self.session.get(self.url, params={"path": path})
        return response.status_code

    def delete_folder(self, path):
        response = self.session.delete(self.url, params={"path": path})
        return response.status_code
