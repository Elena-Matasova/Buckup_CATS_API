from dataclasses import replace

import requests
import time
class CataasApi:

    def __init__(self):
        self.base_url = "https://cataas.com/"

    def get_image(self, text):
        """ Получить ссылку на картинку и картинку с текстом  """

        try:
            url = f"{self.base_url}/cat/says/{text}"
            response = requests.get(url)
            response.raise_for_status()
            return response.content

        except Exception as e:
            print(f"Ошибка при получении картинки {e}.")
            return None

    def get_file_name(self, text):
        """ Получить название файла """
        url = f"{self.base_url}/cat/says/{text}"
        filename = f'{url.split('/')[-1]}'
        filename_clear = filename.replace(' ','')
        return filename_clear

    # def get_image_cat(self, text:str) -> Image:
    #     """ Получить картинку с текстом """
    #     url = self.get_url_cat(text)
    #
    #     try:
    #         response = requests.get(url)
    #         response.raise_for_status()
    #         #Размер файла
    #         file_size = len(response.content)
    #         content_type = response.headers.get('Content-type')
    #
    #         image = Image(
    #             response.content,
    #             text,
    #             #file_size,
    #             response.headers.get('Content-Length'),
    #             #content_type
    #             response.headers.get('Content-type')
    #         )
    #
    #         return image


        # except requests.exceptions.RequestException as e:
        #     print(f"Ошибка при получении картинки {e}.")
        #     return None
