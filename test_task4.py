import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    driver.maximize_window()
    yield driver
    driver.quit()


# Test 1: Radio Button
def test_radio_button(driver):
    radio = driver.find_element(By.XPATH, "//input[@value='radio2']")
    radio.click()
    assert radio.is_selected()


# Test 2: Dropdown
def test_dropdown(driver):
    dropdown = Select(driver.find_element(By.ID, "dropdown-class-example"))
    dropdown.select_by_visible_text("Option2")

    selected = dropdown.first_selected_option.text
    assert selected == "Option2"


# Test 3: Checkbox
def test_checkbox(driver):
    checkbox = driver.find_element(By.ID, "checkBoxOption1")
    checkbox.click()
    assert checkbox.is_selected()


# Test 4: Alert Handling
def test_alert(driver):
    driver.find_element(By.ID, "name").send_keys("Mayuresh")
    driver.find_element(By.ID, "alertbtn").click()

    alert = driver.switch_to.alert
    assert "Mayuresh" in alert.text
    alert.accept()