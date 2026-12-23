# cd tests
# pytest test_gismeteo_site_home_page.py -v
# allure serve allure-results сделать отчет в аллюр

import allure
import pytest


@allure.epic("Сайт Gismeteo")
@allure.feature("Главная страница")
class TestGismeteoHomePage:

    @allure.story("Успешное отображение")
    @allure.title("Проверка видимости логотипа")
    @pytest.mark.smoke
    @allure.label("gismeteo_jira", "NEWAPP-43")
    def test_logo_visible(self, gismeteo_home_page):
        assert gismeteo_home_page.check_logo(), "Логотип Gismeteo не отображается"

    @allure.story("Успешное отображение")
    @allure.title("Проверка отображения элементов авторизации")
    @pytest.mark.smoke
    @allure.label("gismeteo_jira", "NEWAPP-43")
    def test_login_form(self, gismeteo_home_page):
        gismeteo_home_page.open_login()
        assert gismeteo_home_page.check_login_form(), "Элементы формы авторизации не отображаются"

    @allure.story("Успешное отображение")
    @allure.title("Проверка открытия списка поиска местоположения")
    @pytest.mark.regression
    @allure.label("gismeteo_jira", "NEWAPP-43")
    def test_search_dropdown(self, gismeteo_home_page):
        gismeteo_home_page.open_search()
        assert gismeteo_home_page.check_search_dropdown(), "Выпадающий список поиска не отображается"

    @allure.story("Успешный поиск")
    @allure.title("Проверка поиска")
    @pytest.mark.parametrize("city", ["Санкт-Петербург"])
    @pytest.mark.regression
    @allure.label("gismeteo_jira", "NEWAPP-43")
    def test_search_city(self, gismeteo_home_page,city):
        gismeteo_home_page.open_search().fill_city(city)
        gismeteo_home_page.select_saint_petersburg()
        assert gismeteo_home_page.check_saint_petersburg(), "Страница прогноза для Санкт-Петербурга не открылась"

    @allure.story("Успешное отображение")
    @allure.title("Проверка отображения пунктов меню")
    @pytest.mark.smoke
    @allure.label("gismeteo_jira", "NEWAPP-43")
    def test_header_menu(self, gismeteo_home_page):
        assert gismeteo_home_page.check_header_menu(), "Один или несколько пунктов меню не отображаются"

    @allure.story("Успешное отображение")
    @allure.title("Пункт «Карты» активен после перехода")
    @pytest.mark.regression
    @allure.label("gismeteo_jira", "NEWAPP-43")
    def test_maps_menu_active(self, gismeteo_home_page):
        gismeteo_home_page.open_maps()
        assert gismeteo_home_page.check_maps_active(), "Пункт «Карты» не выделен как активный"
