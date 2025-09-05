\
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

DEFAULT_TIMEOUT = 15

def wait_visible(driver, locator, timeout=DEFAULT_TIMEOUT):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))

def wait_clickable(driver, locator, timeout=DEFAULT_TIMEOUT):
    return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))

def wait_url_contains(driver, fragment, timeout=DEFAULT_TIMEOUT):
    WebDriverWait(driver, timeout).until(EC.url_contains(fragment))

def by_id(id_):
    return (By.ID, id_)

def by_name(name):
    return (By.NAME, name)

def by_css(css):
    return (By.CSS_SELECTOR, css)

def by_xpath(xpath):
    return (By.XPATH, xpath)
