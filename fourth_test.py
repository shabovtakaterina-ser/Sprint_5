import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
driver = webdriver.Chrome()
driver.get("https://qa-desk.education-services.ru/")
# Открываем окно входа
driver.find_element(By.XPATH, "//button[text()='Вход и регистрация']").click()
# Заполняем форму входа
WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located((By.NAME, "email"))
)
driver.find_element(By.NAME, "email").send_keys("shabovta123@mail.ru")
driver.find_element(By.NAME, "password").send_keys("379483")
# Нажимаем "Войти"
driver.find_element(By.XPATH, "//button[text()='Войти']").click()
# Ждем загрузки главной страницы
WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "[class*='homePage_homepage']")
    )
)
# Проверяем аватар
avatar = WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "[class*='circleSmall']")
    )
)
assert avatar.is_displayed()

# Проверяем имя пользователя
name = WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "[class*='profileText'][class*='name']")
    )
)
assert name.is_displayed()
time.sleep(5)
driver.quit()
