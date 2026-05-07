from selenium.webdriver.common.by import By


class HeaderLocators:
    # Кнопка «Конструктор» в шапке сайта
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//a[contains(@class, 'AppHeader_header__link') and .//p[contains(text(), 'Конструктор')]]"
    )

    # Кнопка «Лента Заказов» в шапке сайта
    ORDER_FEED_BUTTON = (
        By.XPATH,
        "//a[contains(@class, 'AppHeader_header__link') and .//p[contains(text(), 'Лента Заказов')]]"
    )

    # Кнопка «Личный Кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        "//a[contains(@class, 'AppHeader_header__link') and .//p[contains(text(), 'Личный Кабинет')]]"
    )

    # Логотип Stellar Burgers в шапке сайта
    STELLAR_BURGERS_LOGO = (
        By.XPATH,
        "//*[local-name()='svg' and @width='290' and @height='50']/parent::a"
    )


class MainPageLocators:
    # Заголовок конструктора на главной странице
    CONSTRUCTOR_TITLE = (
        By.XPATH,
        "//h1[contains(text(), 'Соберите бургер')]"
    )

    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_TO_ACCOUNT_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Войти в аккаунт')]"
    )

    # Кнопка «Оформить заказ» появляется после успешной авторизации
    ORDER_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Оформить заказ')]"
    )


class ConstructorPageLocators:
    # Вкладка «Булки» в конструкторе
    BUNS_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab') and .//span[contains(text(), 'Булки')]]"
    )

    # Вкладка «Соусы» в конструкторе
    SAUCES_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab') and .//span[contains(text(), 'Соусы')]]"
    )

    # Вкладка «Начинки» в конструкторе
    FILLINGS_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab') and .//span[contains(text(), 'Начинки')]]"
    )

    # Активная вкладка «Булки»
    ACTIVE_BUNS_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current') and .//span[contains(text(), 'Булки')]]"
    )

    # Активная вкладка «Соусы»
    ACTIVE_SAUCES_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current') and .//span[contains(text(), 'Соусы')]]"
    )

    # Активная вкладка «Начинки»
    ACTIVE_FILLINGS_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current') and .//span[contains(text(), 'Начинки')]]"
    )


class RegistrationPageLocators:
    # Заголовок страницы регистрации
    REGISTRATION_TITLE = (
        By.XPATH,
        "//h2[contains(text(), 'Регистрация')]"
    )

    # Поле ввода имени на странице регистрации
    NAME_INPUT = (
    By.XPATH,
    "//div[contains(@class, 'input') and .//label[contains(text(), 'Имя')]]//input"
    )

    # Поле ввода email на странице регистрации
    EMAIL_INPUT = (
    By.XPATH,
    "//div[contains(@class, 'input') and .//label[contains(text(), 'Email')]]//input"
    )

    # Поле ввода пароля на странице регистрации
    PASSWORD_INPUT = (
        By.XPATH,
        "//input[@type='password' and @name='Пароль']"
    )

    # Кнопка «Зарегистрироваться» на странице регистрации
    REGISTER_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Зарегистрироваться')]"
    )

    # Ссылка «Войти» на странице регистрации
    LOGIN_LINK = (
        By.XPATH,
        "//a[contains(@class, 'Auth_link') and contains(text(), 'Войти')]"
    )

    # Ошибка при вводе некорректного пароля
    INCORRECT_PASSWORD_ERROR = (
        By.XPATH,
        "//p[contains(@class, 'input__error') and contains(text(), 'Некорректный пароль')]"
    )


class LoginPageLocators:
    # Заголовок страницы входа
    LOGIN_TITLE = (
        By.XPATH,
        "//h2[contains(text(), 'Вход')]"
    )

    # Поле ввода email на странице входа
    EMAIL_INPUT = (
        By.XPATH,
        "//div[contains(@class, 'input') and .//label[contains(text(), 'Email')]]//input"
    )

    # Поле ввода пароля на странице входа
    PASSWORD_INPUT = (
        By.XPATH,
        "//input[@type='password' and @name='Пароль']"
    )

    # Кнопка «Войти» на странице входа
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Войти')]"
    )

    # Ссылка «Зарегистрироваться» на странице входа
    REGISTER_LINK = (
        By.XPATH,
        "//a[contains(@class, 'Auth_link') and contains(text(), 'Зарегистрироваться')]"
    )

    # Ссылка «Восстановить пароль» на странице входа
    FORGOT_PASSWORD_LINK = (
        By.XPATH,
        "//a[contains(@class, 'Auth_link') and contains(text(), 'Восстановить пароль')]"
    )


class ForgotPasswordPageLocators:
    # Заголовок страницы восстановления пароля
    FORGOT_PASSWORD_TITLE = (
        By.XPATH,
        "//h2[contains(text(), 'Восстановление пароля')]"
    )

    # Ссылка «Войти» на странице восстановления пароля
    LOGIN_LINK = (
        By.XPATH,
        "//a[contains(@class, 'Auth_link') and contains(text(), 'Войти')]"
    )


class PersonalAccountPageLocators:
    # Ссылка «Профиль» в личном кабинете
    PROFILE_LINK = (
        By.XPATH,
        "//a[contains(@class, 'Account_link') and contains(text(), 'Профиль')]"
    )

    # Ссылка «История заказов» в личном кабинете
    ORDER_HISTORY_LINK = (
        By.XPATH,
        "//a[contains(@class, 'Account_link') and contains(text(), 'История заказов')]"
    )

    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Account_button') and contains(text(), 'Выход')]"
    )