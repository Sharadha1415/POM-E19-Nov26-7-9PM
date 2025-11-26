import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select

class Wrapper:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.ac = ActionChains(driver)

    def click_element(self, ele):
        # self.wait.until(EC.element_to_be_clickable(ele)).click()
        self.driver.find_element(*ele).click()

    def enter_data(self, email, data):
        self.driver.find_element(*email).send_keys(data)

    def ele_visibility(self, ele):
        self.wait.until(EC.visibility_of_element_located(ele))

    def mouse_hover(self, locator):
        ele = self.driver.find_element(*locator)
        self.ac.move_to_element(ele).perform()

    def select_element(self, locator, text):
        element = self.driver.find_element(*locator)
        select_ = Select(element)
        select_.select_by_visible_text(text)
        time.sleep(2)

    def scroll_once(self):
        self.ac.send_keys(Keys.PAGE_DOWN).perform()




































