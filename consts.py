import os

SLASH = '\\' if os.name == 'nt' else '/'
STORAGE_FOLDER_NAME = "uploads"
STORAGE_FOLDER_PATH = f'{os.getcwd()}{SLASH}{STORAGE_FOLDER_NAME}'
IMAGE_TYPES = ['image/png', 'image/jpg', 'image/jpeg']
OTHER_TYPES = [
    'text/plain',
    'application/pdf',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
]
ACCEPT_TYPES = []
ACCEPT_TYPES.extend(OTHER_TYPES)
ACCEPT_TYPES.extend(IMAGE_TYPES)
