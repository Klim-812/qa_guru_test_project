import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class GismeteoHomePage:
    LOGO = (By.CSS_SELECTOR, "header .header-logo svg")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "header .unauthorized-button")
    AUTH_TITLE = (By.CSS_SELECTOR, ".modal.is-showed .auth-title")
    VK_LOGIN = (By.CSS_SELECTOR, ".modal.is-showed .btn-oauth.vk")
    YANDEX_LOGIN = (By.CSS_SELECTOR, ".modal.is-showed .btn-oauth.yandex")

    SEARCH = (By.CSS_SELECTOR, 'input[placeholder="Поиск местоположения"]')
    SEARCH_DROPDOWN = (By.CSS_SELECTOR, ".search-container")
    CITY_RESULT = (
        By.CSS_SELECTOR,
        '.search-container .city-link[href="/weather-sankt-peterburg-4079/"]'
    )

    WEATHER = (By.CSS_SELECTOR, 'header [data-stat-value="weather"]')
    NEWS = (By.CSS_SELECTOR, 'header [data-stat-value="news"]')
    MAPS = (By.CSS_SELECTOR, 'header [data-stat-value="maps"]')
    APPS = (By.CSS_SELECTOR, 'header [data-stat-value="soft"]')
    MAPS_ACTIVE = (By.CSS_SELECTOR, 'header .top-middle [data-stat-value="maps"].is-active')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        return self

    @allure.step("Проверить видимость логотипа")
    def check_logo(self):
        self.wait.until(ec.visibility_of_element_located(self.LOGO))
        return True

    @allure.step("Открыть форму авторизации")
    def open_login(self):
        self.wait.until(ec.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        return self

    @allure.step("Проверить элементы формы авторизации")
    def check_login_form(self):
        self.wait.until(ec.visibility_of_element_located(self.AUTH_TITLE))
        self.wait.until(ec.visibility_of_element_located(self.VK_LOGIN))
        self.wait.until(ec.visibility_of_element_located(self.YANDEX_LOGIN))
        return True

    @allure.step("Открыть поиск местоположения")
    def open_search(self):
        self.wait.until(ec.element_to_be_clickable(self.SEARCH)).click()
        return self

    @allure.step("Проверить выпадающий список")
    def check_search_dropdown(self):
        self.wait.until(ec.visibility_of_element_located(self.SEARCH_DROPDOWN))
        return True

    @allure.step("Ввести город: {city}")
    def fill_city(self, city):
        field = self.wait.until(ec.visibility_of_element_located(self.SEARCH))
        field.clear()
        field.send_keys(city)
        return self

    @allure.step("Выбрать Санкт-Петербург")
    def select_saint_petersburg(self):
        self.wait.until(ec.element_to_be_clickable(self.CITY_RESULT)).click()
        return self

    @allure.step("Проверить открытие прогноза Санкт-Петербурга")
    def check_saint_petersburg(self):
        return self.wait.until(
            ec.url_contains("/weather-sankt-peterburg-4079/")
        )

    @allure.step("Проверить пункты меню в хедере")
    def check_header_menu(self):
        for locator in (self.WEATHER, self.NEWS, self.MAPS, self.APPS):
            self.wait.until(ec.visibility_of_element_located(locator))
        return True

    @allure.step("Открыть карты")
    def open_maps(self):
        self.wait.until(ec.visibility_of_element_located(self.MAPS)).click()
        return self

    @allure.step("Проверить, что пункт «Карты» активен")
    def check_maps_active(self):
        self.wait.until(ec.visibility_of_element_located(self.MAPS_ACTIVE))
        return True
