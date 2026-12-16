import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless=new")  # Запуск без графического интерфейса
options.add_argument("--no-sandbox")  # Отключение песочницы (критично для root в Docker)
options.add_argument("--disable-dev-shm-usage")  # Использование /tmp вместо /dev/shm (решает проблему падения из-за нехватки памяти)
options.add_argument("--disable-gpu")  # Отключение аппаратного ускорения

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield(driver)

    driver.quit()

