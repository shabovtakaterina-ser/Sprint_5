import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
driver = webdriver.Chrome()
driver.get("https://qa-desk.education-services.ru/")
# Открываем окно входа
driver.find_element(By.XPATH, "//button[text()='Вход и регистрация']").click()
# Заполняем форму входа
WebDriverWait(driver, 5).until(
    expected_conditions.visibility_of_element_located((By.NAME, "email"))
)
driver.find_element(By.NAME, "email").send_keys("shab1@mail.ru")
driver.find_element(By.NAME, "password").send_keys("1212")
# Нажимаем "Войти"
driver.find_element(By.XPATH, "//button[text()='Войти']").click()
# 1. Ждём окончания входа: кнопка "Вход и регистрация" пропала из шапки
WebDriverWait(driver, 10).until(
    expected_conditions.invisibility_of_element_located(
        (By.XPATH, "//button[normalize-space()='Вход и регистрация']")
    )
)
# 2. Нажимаем "Разместить объявление", пропуская устаревшие элементы
WebDriverWait(driver, 10, ignored_exceptions=[StaleElementReferenceException]).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//button[contains(@class,'buttonPrimary') and normalize-space()='Разместить объявление']")
    )
).click()
# Поле "Название"
title_input = WebDriverWait(driver, 10).until(
    expected_conditions.visibility_of_element_located((By.NAME, "name"))
)
title_input.send_keys("Телефон")
# Описание
description_input = WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//textarea[@name='description'] | //input[@name='description' and not(@type='hidden')]")
    )
)
description_input.click()
description_input.send_keys("Почти не использовала, новый")
# Цена
price_input = WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable((By.NAME, "price"))
)
price_input.click()
price_input.send_keys("35000")
# Категория
# 1. Открыть выпадающий список категорий (клик по стрелке у поля "Категория")
WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//input[@name='category']/following-sibling::button")
    )
).click()
# 2. Дождаться, пока появится блок с вариантами
WebDriverWait(driver, 10).until(
    expected_conditions.visibility_of_element_located(
        (By.XPATH, "//div[contains(@class, 'dropDownMenu_options')]")
    )
)
# 3. Выбрать "Технологии"
WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//div[contains(@class, 'dropDownMenu_options')]//button[normalize-space()='Технологии']")
    )
).click()
# Город
# 1. Открыть список: клик по стрелке рядом с полем города
WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//input[@name='city']/following-sibling::*[1]")
    )
).click()
# 2. Дождаться, пока список появится
WebDriverWait(driver, 10).until(
    expected_conditions.visibility_of_element_located(
        (By.XPATH, "//div[contains(@class, 'dropDownMenu_options')]")
    )
)
# 3. Выбрать "Москва"
WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//div[contains(@class, 'dropDownMenu_options')]//*[normalize-space()='Москва']")
    )
).click()
# Состояние "Новый"
new_label = WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//div[contains(@class, 'createListing_inputRadio')]//label[normalize-space()='Новый']")
    )
)
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", new_label)
new_label.click()
# Нажимаем "Опубликовать"
WebDriverWait(driver, 10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, "//button[text()='Опубликовать']")
    )
).click()
import time
# 2. Переходим в профиль: клик по аватару
time.sleep(2)  # даём странице завершить переход после публикации
avatar = WebDriverWait(driver, 10).until(
    expected_conditions.presence_of_element_located(
        (By.XPATH, "//button[contains(@class, 'circleSmall')]")
    )
)
driver.execute_script("arguments[0].click();", avatar)
# Прокручиваем к блоку "Мои объявления"
my_ads = WebDriverWait(driver, 10).until(
    expected_conditions.presence_of_element_located(
        (By.XPATH, "//*[contains(text(), 'Мои объявления')]")
    )
)
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", my_ads)
time.sleep(3)