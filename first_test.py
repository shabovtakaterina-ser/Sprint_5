import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
driver = webdriver.Chrome()
driver.get("https://qa-desk.education-services.ru/")
email = f"shabovta{random.randint(100000, 999999)}@mail.ru"
# Открываем окно входа
driver.find_element(By.XPATH, "//button[text()='Вход и регистрация']").click()
# Переходим к регистрации
WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
(By.XPATH, "//button[text()='Нет аккаунта']")))
driver.find_element(By.XPATH, "//button[text()='Нет аккаунта']").click()
# Заполняем форму
WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.NAME, "email")))
driver.find_element(By.NAME, "email").send_keys(email)
driver.find_element(By.NAME, "password").send_keys("379483")
driver.find_element(By.NAME, "submitPassword").send_keys("379483")
# Нажимаем "Создать аккаунт"
driver.find_element(By.XPATH, "//button[text()='Создать аккаунт']").click()
# Ждем загрузки главной страницы
WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
(By.CSS_SELECTOR, "[class*='homePage_homepage']")))
avatar = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "[class*='circleSmall']")))
assert avatar.is_displayed()
name = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "[class*='profileText'][class*='name']")))
assert name.is_displayed()
time.sleep(5)
driver.quit()

