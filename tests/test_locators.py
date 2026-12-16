from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import allure

def test_login_page_elements_css(driver):
    driver.get("https://the-internet.herokuapp.com/login")

    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    submit = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )
    ### Более устойчивый к изменениям css_selector; так как не зависит от текста кнопки
    css_button = driver.find_element(
        By.CSS_SELECTOR, "button.radius"
    )
    xpath_button = driver.find_element(
        By.XPATH, "//button[normalize-space()='Login']"
    )

    assert css_button.text == xpath_button.text
    assert username.is_displayed()
    assert password.is_displayed()
    assert submit.is_displayed()

def test_ec_wait(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    #time.sleep(1)
    #message = driver.find_element(By.CSS_SELECTOR, "#finish h4")
    message = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))
    )
    assert message.text == "Hello World!"


def test_implicit_wait(driver):
    try:
        driver.implicitly_wait(10)

        driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

        driver.find_element(By.CSS_SELECTOR, "#start button").click()
        message = driver.find_element(By.CSS_SELECTOR, "#finish h4")

        assert message.text == "Hello World!"
    except Exception:
        allure.attach(driver.get_screenshot_as_png(),
                name="failure-screenshot",
                attachment_type=allure.attachment_type.PNG)
        raise
