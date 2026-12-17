import os
import pytest
import time

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.remote.client_config import ClientConfig
from pages.lenta_site_home_page import LentaSiteHomePage
from selenium.webdriver.support.ui import WebDriverWait
from utils import attach

load_dotenv(override=True)


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        default="True",
        choices=("True", "False", "true", "false"),  # Jenkins только строчные понимает для Bool
        help="Headless mode"
    )
    parser.addoption(
        "--window_size",
        default="1920,1080",
        help="Window size (e.g. 1920,1080)"
    )
    parser.addoption(
        "--browser",
        default="chrome",
        choices=("chrome", "firefox", "safari", "opera", "edge"),
        help="Browser to use"
    )
    parser.addoption(
        "--base_url",
        default="https://lenta.com/",
        help="Site URL"
    )
    parser.addoption(
        "--remote_url",
        default="",
        help="Selenoid URL (without auth)"
    )


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless").lower() == "true"
    window_size = request.config.getoption("--window_size")
    base_url = request.config.getoption("--base_url")
    remote_url = request.config.getoption("--remote_url")

    options = webdriver.ChromeOptions()

    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument(
        "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.8154.59 Safari/537.36"
    )
    options.add_argument("--disable-features=LocalNetworkAccessChecks,IsolateOrigins,site-per-process")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    if headless:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={window_size}")

    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

    # Помощь от ИИ как обойти серт
    # if remote_url:
    #     # Берем логин и пароль (локально из .env, в Jenkins - из переменных окружения)
    #     login = os.getenv("LOGIN")
    #     password = os.getenv("PASSWORD")
    #
    #     # Собираем URL
    #     auth_url = f"https://{login}:{password}@{remote_url}"
    #
    #     selenoid_capabilities = {
    #         "browserName": browser,
    #         "selenoid:options": {
    #             "enableVNC": True,
    #             "enableVideo": True
    #         }
    #     }
    #     options.capabilities.update(selenoid_capabilities)
    #
    #     drv = webdriver.Remote(command_executor=auth_url, options=options)
    if remote_url:
        login = os.getenv("LOGIN")
        password = os.getenv("PASSWORD")

        # Разбираем remote_url — ClientConfig ждёт host без https://
        host = remote_url.replace("https://", "").replace("http://", "").split("/")[0]

        client_config = ClientConfig(
            remote_server_addr=host,
            ignore_certificates=True,
            username=login,
            password=password,
            keep_alive=True,
        )

        selenoid_capabilities = {
            "browserName": browser,
            "selenoid:options": {
                "enableVNC": True,
                "enableVideo": True
            }
        }
        options.capabilities.update(selenoid_capabilities)

        drv = webdriver.Remote(
            command_executor=f"https://{remote_url}",
            options=options,
            client_config=client_config,
        )
    else:
        drv = webdriver.Chrome(options=options)

    drv.get(base_url)

    time.sleep(5)  # даём Qrator время на проверку

    WebDriverWait(drv, 15).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )
    yield drv

    attach.add_screenshot(drv)
    attach.add_page_source(drv)
    attach.add_console_logs(drv)
    if remote_url:
        attach.add_video(drv)

    drv.quit()


@pytest.fixture(scope="function")
def lenta_site_home_page(driver):
    return LentaSiteHomePage(driver).open()
