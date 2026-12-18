import os
import pytest

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from pages.gismeteo_site_home_page import GismeteoHomePage
from utils import attach

load_dotenv(override=True)


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        default="True",
        choices=("True", "False", "true", "false"),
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
        default="https://www.gismeteo.ru/",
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

    if headless:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={window_size}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

    if remote_url:
        login = os.getenv("LOGIN")
        password = os.getenv("PASSWORD")
        auth_url = f"https://{login}:{password}@{remote_url}"

        selenoid_capabilities = {
            "browserName": browser,
            "selenoid:options": {
                "enableVNC": True,
                "enableVideo": True
            }
        }
        options.capabilities.update(selenoid_capabilities)

        drv = webdriver.Remote(command_executor=auth_url, options=options)
    else:
        drv = webdriver.Chrome(options=options)

    drv.get(base_url)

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
def gismeteo_home_page(driver):
    return GismeteoHomePage(driver).open()
