import random


class UserData:
    # Имя пользователя для регистрации
    NAME = 'Владимир'

    # Корректный пароль: минимум 6 символов
    PASSWORD = 'password123'

    # Некорректный пароль: меньше 6 символов
    INVALID_PASSWORD = '12345'

    # Домены для почты
    DOMAINS = ['yandex.ru', 'mail.ru']


def generate_email():
    # Генерация уникального email для регистрации
    cohort_number = random.randint(1, 99)
    random_number = random.randint(100, 999)
    domain = random.choice(UserData.DOMAINS)
    
    return f'vladimir_baulin_{cohort_number}_{random_number}@{domain}'