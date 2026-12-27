from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_forms():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
    )

    driver.find_element(By.NAME, "first-name").send_keys("Иван")

    driver.find_element(By.NAME, "last-name").send_keys("Петров")

    driver.find_element(By.NAME, "address").send_keys("Ленина, 55-3")

    driver.find_element(By.NAME, "e-mail").send_keys("test@skypro.com")

    driver.find_element(By.NAME, "phone").send_keys("+7985899998787")

    driver.find_element(By.NAME, "zip-code").clear()

    driver.find_element(By.NAME, "city").send_keys("Москва")

    driver.find_element(By.NAME, "country").send_keys("Россия")

    driver.find_element(By.NAME, "job-position").send_keys("QA")

    driver.find_element(By.NAME, "company").send_keys("SkyPro")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains("data-types-submitted"))

    zip_code_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "zip-code"))
    )

    assert "alert-danger" in zip_code_element.get_attribute("class")

    elements_to_check = [
        "first-name",
        "last-name",
        "address",
        "e-mail",
        "phone",
        "city",
        "country",
        "job-position",
        "company",
    ]

    for element_id in elements_to_check:
        element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, element_id))
        )
        # Проверка, что класс элемента содержит 'alert-success'
        assert "alert-success" in element.get_attribute("class")

    driver.quit()
