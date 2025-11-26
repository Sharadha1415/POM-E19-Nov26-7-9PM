import time

from utilities.generic_utilities import Wrapper
from object_repository.desktop_page_locators import DesktopPageLocators

desktop = DesktopPageLocators()

class DesktopPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def sort_by(self, option):
        self.wrap.select_element(desktop.order_by, option)

    def view_as(self, option):
        self.wrap.select_element(desktop.view_by, option)

    def scroll_to_simple_comp(self):
        self.wrap.scroll_once()
        time.sleep(2)

    def click_on_simple_comp(self):
        self.wrap.click_element(desktop.simple_comp)
        time.sleep(2)
    











































