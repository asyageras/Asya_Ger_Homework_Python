from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.get("https://gitflic.ru/")

    driver.add_cookie(
        {
            "name": "SESSION",
            "value": "ZTM0ZDg5MTUtYWViOC00ZWE0LThiY2YtOTY0N2FiOGM5NmQy",
            "domain": "gitflic.ru",
        }
    )
    driver.refresh()

    driver.get("https://gitflic.ru/user/anastasiya1")

    url_user1 = driver.current_url

    driver.delete_all_cookies()

    driver.add_cookie(
        {
            "name": "SESSION",
            "value": "YTVlODMwZTAtODg2Yi00Y2M2LTlkZWMtN2E5MzU3MWM2ZDMy",
            "domain": "gitflic.ru",
        }
    )
    driver.refresh()

    driver.get("https://gitflic.ru/user/anastasiya2")

    url_user2 = driver.current_url

    driver.delete_all_cookies()

    assert url_user1 != url_user2

    driver.quit()
