import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.action_chains import ActionChains


class LentaSiteHomePage:
    LOGO = (By.CLASS_NAME, "logo__img")

    BUTTON_CATALOG = (By.CSS_SELECTOR, '[automation-id="button-catalog"]')
    LEFT_BAR_CATALOGUE = (By.CSS_SELECTOR, '[automation-id="left-bar-catalogue-popup"]')
    RIGHT_BAR_CATALOGUE = (By.CSS_SELECTOR, '[automation-id="right-bar-catalogue-popup"]')

    FIELD_INPUT_SEARCH = (By.CSS_SELECTOR, '[automation-id="header-search-input"]')
    BUTTON_SEARCH = (By.CSS_SELECTOR, '[automation-id="headerSearchButton"]')
    SEARCH_PREVIEW = (By.CSS_SELECTOR, '[automation-id="search-preview"]')
    SEARCH_RESULTS_TITLE = (By.CSS_SELECTOR, "h1[class*='search-page-head-title']")

    BUTTON_LOGIN = (By.CSS_SELECTOR, '[automation-id="login-button"]')
    MODAL_WINDOW_AUTH = (By.CSS_SELECTOR, '[automation-id="popup-registry"]')
    MODAL_HEADING_AUTH = (By.CSS_SELECTOR, '[automation-id="dialog-auth"]')
    MODAL_SUBHEADING_AUTH = (By.CSS_SELECTOR, '[automation-id="sub-heading-auth-dialog"]')
    BUTTON_CLOSE_MODAL = (By.CSS_SELECTOR, '[automation-id="dialog-close-desktop-button"]')
    FIELD_INPUT_PHONE = (By.CSS_SELECTOR, '[automation-id="input-phone"]')
    CHECK_BOX_MARKETING = (By.CSS_SELECTOR, '[automation-id="checkbox-marketing"]')
    CHECK_BOX_RULES = (By.CSS_SELECTOR, '[automation-id="checkbox-rules-accept"]')
    BUTTON_GET_CODE = (By.CSS_SELECTOR, '[automation-id="get-code"] button')
    BUTTON_CREATE_BUSINESS_ACC = (By.CSS_SELECTOR, '[automation-id="create-business-account-button"]')

    BUTTON_CART = (By.CSS_SELECTOR, '[automation-id="button-cart"]')
    BANNER_EMPTY_CART = (By.CSS_SELECTOR, '[automation-id="cart-empty"]')  # текст еще есть
    BUTTON_START_SHOPPING = (By.CSS_SELECTOR, '[automation-id="cart-empty-start-shopping-button"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        return self

    @allure.step("Проверка видимости логотипа на главной странице")
    def check_home_page_logo(self):
        self.wait.until(ec.visibility_of_element_located(self.LOGO))
        return True

    @allure.step("Нажатие на кнопку Каталог")
    def click_catalog_button(self):
        button = self.wait.until(ec.element_to_be_clickable(self.BUTTON_CATALOG))
        button.click()
        return self

    @allure.step("Нажатие на кнопку Найти")
    def click_search_button(self):
        button = self.wait.until(ec.element_to_be_clickable(self.BUTTON_SEARCH))
        button.click()
        return self

    @allure.step("Проверка видимости панели каталога")
    def visibility_catalog_panel(self):
        self.wait.until(ec.visibility_of_element_located(self.LEFT_BAR_CATALOGUE))
        self.wait.until(ec.visibility_of_element_located(self.RIGHT_BAR_CATALOGUE))
        return True

    @allure.step("Поиск через поле ввода")
    def fill_field_input(self, product):
        field = self.wait.until(ec.visibility_of_element_located(self.FIELD_INPUT_SEARCH))
        field.clear()
        field.send_keys(product)
        return self

    @allure.step("Получить заголовок результатов поиска")
    def get_search_results_title(self):
        title = self.wait.until(ec.visibility_of_element_located(self.SEARCH_RESULTS_TITLE))
        return title.text

    @allure.step("Нажатие на кнопку Войти")
    def click_login_button(self):
        button = self.wait.until(ec.element_to_be_clickable(self.BUTTON_LOGIN))
        ActionChains(self.driver).move_to_element(button).click().perform()
        return self

    @allure.step("Открылось ли модальное окно авторизации")
    def is_login_modal_opened(self):
        self.wait.until(ec.visibility_of_element_located(self.MODAL_WINDOW_AUTH))
        return True

    @allure.step("Модальное окно авторизации закрыто")
    def is_login_modal_closed(self):
        return self.wait.until(ec.invisibility_of_element_located(self.MODAL_WINDOW_AUTH))

    @allure.step("Ожидание появления модалки авторизации в DOM")
    def wait_login_modal_in_dom(self):
        return self.wait.until(ec.presence_of_element_located(self.MODAL_WINDOW_AUTH))

    @allure.step("Видимость заголовка и подзаголовка формы логина")
    def is_heading_and_subheading_visible(self):
        self.wait.until(ec.visibility_of_element_located(self.MODAL_HEADING_AUTH))
        self.wait.until(ec.visibility_of_element_located(self.MODAL_SUBHEADING_AUTH))
        return True

    @allure.step("Видимость поля ввода телефона")
    def visibility_phone_field(self):
        self.wait.until(ec.visibility_of_element_located(self.FIELD_INPUT_PHONE))
        return True

    @allure.step("Ввод номера телефона")
    def fill_phone_number(self, phone):
        field = self.wait.until(ec.visibility_of_element_located(self.FIELD_INPUT_PHONE))
        field.clear()
        field.send_keys(phone)
        return self

    @allure.step("Видимость чекбоксов согласий")
    def visibility_checkboxes_acc(self):
        self.wait.until(ec.visibility_of_element_located(self.CHECK_BOX_MARKETING))
        self.wait.until(ec.visibility_of_element_located(self.CHECK_BOX_RULES))
        return True

    @allure.step("Видимость кнопки 'получить код'")
    def is_button_get_code_disabled(self):
        button = self.wait.until(ec.visibility_of_element_located(self.BUTTON_GET_CODE))
        return not button.is_enabled()

    @allure.step("Кнопка 'Получить код' видима и кликабельна")
    def wait_button_get_code_clickable(self):
        return self.wait.until(ec.element_to_be_clickable(self.BUTTON_GET_CODE))

    @allure.step("Видимость кнопки 'создать бизнес аккаунт'")
    def visibility_button_create_business_acc(self):
        self.wait.until(ec.element_to_be_clickable(self.BUTTON_CREATE_BUSINESS_ACC))
        return True

    @allure.step("Закрытие формы авторизации")
    def close_login_form(self):
        button = self.wait.until(ec.element_to_be_clickable(self.BUTTON_CLOSE_MODAL))
        button.click()
        return self

    @allure.step("Открытие пустой корзины")
    def open_empty_cart(self):
        self.wait.until(ec.element_to_be_clickable(self.BUTTON_CART)).click()
        return self

    @allure.step("Проверка баннера в пустой корзине")
    def banner_empty_cart(self):
        self.wait.until(ec.visibility_of_element_located(self.BANNER_EMPTY_CART))
        self.wait.until(ec.visibility_of_element_located(self.BUTTON_START_SHOPPING))
        return True

    @allure.step("Проверка кнопки 'начать покупки'")
    def button_start_shopping(self):
        self.wait.until(ec.visibility_of_element_located(self.BUTTON_START_SHOPPING))
        return True
