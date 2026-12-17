from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
driver = webdriver.Chrome()
driver.get("https://qa-desk.education-services.ru/")
# Нажимаем кнопку "Разместить объявление"
WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//button[text()='Разместить объявление']")
    )
).click()
# Ждём, что появился заголовок модального окна
title_element = WebDriverWait(driver, 10).until(
    expected_conditions.visibility_of_element_located(
        (By.XPATH, "//*[contains(text(), 'Чтобы разместить объявление')]")
    )
)
# Проверяем текст заголовка
title = title_element.text
assert "Чтобы разместить объявление" in title, f"Неверный заголовок: {title}"
assert "авторизуйтесь" in title, f"Неверный заголовок: {title}"
print("Модальное окно отображается, заголовок верный")
driver.quit()