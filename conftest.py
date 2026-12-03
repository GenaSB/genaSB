import os
import pytest
from selenium import webdriver
from pages.login_page import login_page
from pages.cart_page import Cart_page


@pytest.fixture
def driver():
    """Фикстура: создание драйвера, авторизация, очистка корзины"""
    options = webdriver.ChromeOptions()
    options.add_argument("--guest")
    options.add_experimental_option("detach", True)

    # Если мы в CI (GitHub Actions) — включаем headless-режим
    if os.getenv('CI'):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        print("Running in CI mode: Headless Chrome")
    else:
        print("Running in local mode: Visible Chrome")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    # Авторизация
    login = login_page(driver)
    login.authorization()

    # Очистка корзины перед тестом
    cart = Cart_page(driver)
    cart.clear_cart()

    yield driver

    driver.quit()