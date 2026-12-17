from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.color import Color
driver = webdriver.Chrome()
driver.get("https://qa-desk.education-services.ru/")

driver.find_element(By.XPATH, "//button[text()='Вход и регистрация']").click()
WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located((By.XPATH, "//button[text()='Нет аккаунта']"))
)
driver.find_element(By.XPATH, "//button[text()='Нет аккаунта']").click()
WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located((By.NAME, "email"))
)
driver.find_element(By.NAME, "email").send_keys("shab1@mail.ru")
driver.find_element(By.NAME, "password").send_keys("1212")
driver.find_element(By.NAME, "submitPassword").send_keys("1212")
driver.find_element(By.XPATH, "//button[text()='Создать аккаунт']").click()

wrapper = WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located(
        (By.XPATH, "//input[@name='email']/parent::div[contains(@class, 'inputError')]")
    )
)
border_color = Color.from_string(wrapper.value_of_css_property("border-top-color"))
assert border_color == Color.from_string("#ff6972"), f"Цвет рамки: {border_color.hex}"
error_text = driver.find_element(By.XPATH, "//span[contains(@class, 'input_span')]").text
assert error_text == "Ошибка", f"Текст ошибки: {error_text}"
print("Тест пройден: рамка красная, ошибка показана")
driver.quit()