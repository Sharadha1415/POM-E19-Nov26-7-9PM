import time
from utilities.generic_utilities import Wrapper
from object_repository.simplecomputers_locators import SimpleComputerPageLocators

simp_comp = SimpleComputerPageLocators()

class SimpleComputerPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def select_processor(self):
        self.wrap.click_element(simp_comp.processor)

    def add_to_cart(self):
        self.wrap.click_element(simp_comp.add_to_cart_btn)
        time.sleep(2)

    def close_statusbar(self):
        self.wrap.click_element(simp_comp.close_btn)

    def click_shopping_cart(self):
        self.wrap.click_element(simp_comp.cart_btn)






































