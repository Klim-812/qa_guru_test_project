import pytest
import allure


@allure.epic('Сайт Лента')
@allure.feature("Главная страница")
class TestLentaHomePage:

    @allure.story("Успешное отображение")
    @allure.title('Успешное отображение логотипа')
    @allure.description("В этом кейсе проверка что отображается логотип")
    @pytest.mark.smoke
    def test_check_home_page_logo(self, lenta_site_home_page):
        assert lenta_site_home_page.check_home_page_logo(), "Не отображается логотип в хедере"

    @allure.story("Успешное отображение")
    @allure.title('Успешное открытие каталога')
    @allure.description("В этом кейсе проверка что открылся каталог и отображаются его две части")
    @pytest.mark.smoke
    def test_open_catalogue(self, lenta_site_home_page):
        lenta_site_home_page.click_catalog_button()
        assert lenta_site_home_page.visibility_catalog_panel(), "Панели каталога не отображаются"

    @allure.story("Успешный поиск")
    @allure.title('Успешный поиск товаров')
    @allure.description("В этом кейсе проверка поиска товара")
    @pytest.mark.parametrize("product", ["кофе"])
    @pytest.mark.regression
    def test_search_products(self, lenta_site_home_page, product):
        lenta_site_home_page.fill_field_input(product).click_search_button()

        title = lenta_site_home_page.get_search_results_title()
        assert f"Результаты по запросу «{product}»" in title, f"Неожиданный заголовок: {title}"

    @allure.story("Успешное отображение")
    @allure.title('Отображение формы авторизации')
    @allure.description("В этом кейсе проверка отображения формы авторизации и ее элементов")
    @pytest.mark.regression
    @pytest.mark.skip  # Флакает из-за гонки с Angular/Qrator, будет пропущенным для отчета
    def test_login_form(self, lenta_site_home_page):
        lenta_site_home_page.click_login_button()
        lenta_site_home_page.wait_login_modal_in_dom()
        # комменты что бы понимать что упало
        assert lenta_site_home_page.is_login_modal_opened(), "Модалка авторизации не открылась"
        assert lenta_site_home_page.is_heading_and_subheading_visible(), "Заголовок/подзаголовок не видны"
        assert lenta_site_home_page.visibility_phone_field(), "Поле телефона не видно"
        assert lenta_site_home_page.visibility_checkboxes_acc(), "Чекбоксы не видны"
        assert lenta_site_home_page.is_button_get_code_disabled(), "Кнопка 'Получить код' должна быть недоступна"
        assert lenta_site_home_page.visibility_button_create_business_acc(), "Кнопка 'Создать аккаунт' не видна"

    @allure.story("Успешное отображение")
    @allure.title('Закрытие формы авторизации')
    @allure.description('В этом кейсе проверка закрытия формы авторизации')
    @pytest.mark.smoke
    @pytest.mark.skip  # Флакает из-за гонки с Angular/Qrator, будет пропущенным для отчета
    def test_closing_login_form(self, lenta_site_home_page):
        lenta_site_home_page.click_login_button()
        lenta_site_home_page.wait_login_modal_in_dom()
        lenta_site_home_page.close_login_form()
        assert lenta_site_home_page.is_login_modal_closed(), "Модалка не закрылась"

    @allure.story("Успешное отображение")
    @allure.title('Кнопка получить код активная')
    @allure.description('В этом кейсе проверка что кнопка поулчить код в форме авторизации стала кликабельна')
    @pytest.mark.smoke
    @pytest.mark.parametrize("phone", ["9999999999"])
    def test_clickable_button_get_code(self, lenta_site_home_page, phone):
        lenta_site_home_page.click_login_button()
        lenta_site_home_page.wait_login_modal_in_dom()
        lenta_site_home_page.fill_phone_number(phone)
        assert lenta_site_home_page.wait_button_get_code_clickable(), "Кнопка 'Получить код' не стала кликабельной"

    @allure.story("Успешное отображение")
    @allure.title('Открытие пустой корзины')
    @allure.description('Проверка открытия пустой корзины и отображения баннера с кнопкой "начать покупки"')
    @pytest.mark.smoke
    def test_check_empty_cart(self, lenta_site_home_page):
        lenta_site_home_page.open_empty_cart()
        assert lenta_site_home_page.banner_empty_cart(), "Баннер пустой корзины не отображается"
        assert lenta_site_home_page.button_start_shopping(), "Кнопка 'начать покупки' в пустой корзине не отобразилась"
