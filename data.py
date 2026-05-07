import random


class UserData:
    # Имя пользователя для регистрации
    NAME = 'Владимир'

    # Корректный пароль: минимум 6 символов
    PASSWORD = 'password123'

    # Некорректный пароль: меньше 6 символов
    INVALID_PASSWORD = '12345'


def generate_email():
    # Генерация уникального email для регистрации
    random_number = random.randint(100, 999)
    return f'vladimir_baulin_45_{random_number}@yandex.ru'