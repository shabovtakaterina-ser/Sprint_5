from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from data import BASE_URL, EMAIL, PASSWORD


class TestAuth:

    def test_logout_user(self, driver):
        driver.get(BASE_URL)

        # Открываем окно входа
        driver.find_element(By.XPATH, "//button[text()='Вход и регистрация']").click()

        # Заполняем форму входа
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located((By.NAME, "email"))
        )
        driver.find_element(By.NAME, "email").send_keys(EMAIL)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)

        # Нажимаем "Войти"
        driver.find_element(By.XPATH, "//button[text()='Войти']").click()

        # Выходим из профиля
        WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable((By.XPATH, "//button[text()='Выйти']"))
        ).click()

        # Проверяем, что аватар и имя пропали
        assert WebDriverWait(driver, 5).until(
            expected_conditions.invisibility_of_element_located(
                (By.CSS_SELECTOR, "[class*='circleSmall']")
            )
        )
        assert WebDriverWait(driver, 5).until(
            expected_conditions.invisibility_of_element_located(
                (By.CSS_SELECTOR, "[class*='profileText'][class*='name']")
            )
        )

        # Проверяем, что снова видна кнопка "Вход и регистрация"
        button = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                (By.XPATH, "//button[text()='Вход и регистрация']")
            )
        )
        assert button.is_displayed()