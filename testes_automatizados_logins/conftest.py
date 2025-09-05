\
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="session")
def artifacts_dir():
    path = os.path.abspath(os.path.join(os.path.dirname(__file__), "artifacts"))
    os.makedirs(path, exist_ok=True)
    return path

@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # descomente para rodar sem UI
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    service = ChromeService(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)
    yield drv
    drv.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Captura screenshot em falhas
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        artifacts_dir = item.funcargs.get("artifacts_dir")
        if driver and artifacts_dir:
            safe_name = item.name.replace("/", "_").replace("\\", "_")
            png_path = os.path.join(artifacts_dir, f"{safe_name}.png")
            try:
                driver.save_screenshot(png_path)
                rep.longrepr = f"{rep.longrepr}\n\n[SCREENSHOT SALVO] {png_path}"
            except Exception as e:
                # Não quebra o relatório caso não seja possível salvar
                rep.longrepr = f"{rep.longrepr}\n\n[FALHA AO SALVAR SCREENSHOT] {e}"
