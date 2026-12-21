import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)
    # 1. Откройте страницу https://the-internet.herokuapp.com/dynamic_loading/2
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    # 2. Найдите и нажмите на кнопку "Start"
    start_btn = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button"))
    )
    start_btn.click()

    # 3. Дождитесь появления текста "Hello World!"
    hello_world_element = wait.until(
        EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "#finish"), "Hello World!"
        )
    )
    hello_world_element = driver.find_element(By.CSS_SELECTOR, "#finish")
    assert hello_world_element.text == "Hello World!"

    # 4. Сделайте скриншот страницы

    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    driver.save_screenshot("screenshots/screenshot.png")
    # 5. Проверьте, что появившийся текст равен "Hello World!"
    assert (
        hello_world_element.text == "Hello World!"
    ), "Сообщение 'Hello World!' не появилось"

    driver.quit()
