\
import pytest
from utils import wait_visible, wait_clickable, wait_url_contains, by_id, by_name, by_css, by_xpath

@pytest.mark.saucedemo
def test_login_valido_saucedemo(driver):
    driver.get("https://www.saucedemo.com/")
    wait_visible(driver, by_id("user-name")).send_keys("standard_user")
    wait_visible(driver, by_id("password")).send_keys("secret_sauce")
    wait_clickable(driver, by_id("login-button")).click()

    # Valida URL e inventário
    wait_url_contains(driver, "inventory")
    wait_visible(driver, by_css(".inventory_list"))


@pytest.mark.heroku
def test_login_valido_the_internet_herokuapp(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    wait_visible(driver, by_id("username")).send_keys("tomsmith")
    wait_visible(driver, by_id("password")).send_keys("SuperSecretPassword!")
    wait_clickable(driver, by_css("button[type='submit']")).click()

    wait_url_contains(driver, "/secure")
    flash = wait_visible(driver, by_id("flash"))
    assert "You logged into a secure area!" in flash.text


@pytest.mark.practicetestautomation
def test_login_valido_practice_test_automation(driver):
    driver.get("https://practicetestautomation.com/practice-test-login/")
    wait_visible(driver, by_id("username")).send_keys("student")
    wait_visible(driver, by_id("password")).send_keys("Password123")
    wait_clickable(driver, by_id("submit")).click()

    # A página de sucesso normalmente contém este título e/ou URL
    # Tentamos validar ambos de forma resiliente.
    try:
        success_title = wait_visible(driver, by_xpath("//h1[contains(., 'Logged In Successfully')]"))
        assert "Logged In Successfully" in success_title.text
    finally:
        # Em alguns momentos o site usa URL dedicada
        # Validar ao menos um indicador de sucesso
        pass


@pytest.mark.orangehrm
def test_login_valido_orangehrm_demo(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/")
    wait_visible(driver, by_name("username")).send_keys("Admin")
    wait_visible(driver, by_name("password")).send_keys("admin123")
    wait_clickable(driver, by_css("button[type='submit']")).click()

    # Dashboard: valida URL e um elemento típico do Dashboard
    wait_url_contains(driver, "/dashboard")
    # Título "Dashboard" (UI atual usa <h6> em muitos cards/títulos)
    wait_visible(driver, by_xpath("//h6[contains(., 'Dashboard')]"))
