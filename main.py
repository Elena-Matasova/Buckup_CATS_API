from yandex_disk import YandexDisk
from cataas_api import CataasApi
#from settings import yd_token
import json

def main():

    # Входные данные
    text = input("Введите текст картинки: ")
    text = text.replace(' ','')
    token = input("Введите токен Яндекс Диска: ")
    base_folder = 'SPD-138'

    # Экземпляры классов
    cat_api = CataasApi()
    yd_api = YandexDisk(token=token)

    yd_api.create_folder(base_folder) #Создаем папку
    local_path = cat_api.get_image(text) #Получаем картинку c текстом
    file_name = cat_api.get_file_name(text) #Получаем наименование файла с картинкой
    remote_path = f'{base_folder}/{file_name}' #Создаем путь загрузки
    yd_api.upload_image(local_path, remote_path) #Загружаем картинку

    #Создаем словарь для файла json с наименованием и размером картинки
    image_info = {
         'file_name': file_name,
         'file_size': len(local_path)
    }

    # Записываем информацию из словаря в json файл
    with open('image_info.json', 'a', encoding='utf-8') as file:
        json.dump(image_info, file, ensure_ascii=False, indent=4)
        file.write('\n')

        print('Информация записана в файл image_info.json')

if __name__ == "__main__":
    main()



