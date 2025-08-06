import requests
import os
import shutil


def download_picture(folder, file_name, picture_link):
    file_path = os.path.join(folder,file_name)
    response = requests.get(picture_link)
    response.raise_for_status()
    with open(file_path, 'wb') as file:
        file.write(response.content)


def main():
    folder = 'dogs_pictures'
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    if not os.path.isdir(folder):
        os.mkdir(folder)
    for number in range(1,51):
        url = 'https://random.dog/woof.json'
        params = {'filter':'mp4,webm'}
        response = requests.get(url, params=params)
        response.raise_for_status()
        picture_link = response.json()['url']
        link, picture_extension = os.path.splitext(picture_link)
        file_name = f'dog_{number}{picture_extension}'
        download_picture(folder, file_name, picture_link)

        
if __name__ == '__main__':
    main()





