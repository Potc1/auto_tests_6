from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

def test_iframe(driver):
    driver.get("https://the-internet.herokuapp.com/iframe")
    frame = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "mce_0_ifr"))
    )
    driver.switch_to.frame(frame)

    editor = driver.find_element(By.ID, "tinymce")
    editor.clear()
    editor.click()
    editor.send_keys("UI automation test")
    assert editor.text == "UI automation test"

    driver.switch_to.default_content()

    title = driver.find_element(By.CSS_SELECTOR, ".example h3")

    assert title.is_displayed()

