import requests
import json

class YandexDisk:
    def __init__(self, token):
        self.token = token
        self.base_url = 'https://cloud-api.yandex.net/v1/disk/resources'
        #self.base_folder = 'SPD-138'
        self.headers = {'Authorization': f'OAuth {self.token}'}

    def create_folder(self, base_folder) -> bool:
        """ Создание папки на Яндекс Диске """
        params = {'path': base_folder}
        response = requests.put(self.base_url, headers=self.headers, params=params)

        if response.status_code not in  (201, 409):
            response.raise_for_status()

    def upload_image(self, local_path, remote_path: str) -> bool:
        """ Загрузка файла на Яндекс Диск """

        # Получаем URL для загрузки
        url = f'{self.base_url}/upload'
        params = {'path': remote_path, 'overwrite': 'true'}
        upload_info = requests.get(url, headers=self.headers, params=params)
        upload_info.raise_for_status()

        url_upload = upload_info.json()['href']

        #Загружаем файл
        try:
            upload_response = requests.put(url_upload, data=local_path)
            upload_response.raise_for_status()
            print("Загрузка картинки прошла успешно")
            return True

        except Exception as e:
            print(f"Ошибка загрузки файла: {e}")
            return False
