import time
from utilities.generic_utilities import Wrapper
from object_repository.homepage_locators import HomePageLocators

home = HomePageLocators()

class HomePage:

    def __init__(self, driver):
        self.driver = driver        ## self.driver --> driver
        self.wrap = Wrapper(driver)

    def click_login(self):
        self.wrap.click_element(home.login_link)
        time.sleep(1)

    def verify_succesfull_login(self):
        self.wrap.ele_visibility(home.logout_link)

    def hover_to_computers(self):
        self.wrap.mouse_hover(home.comp)

    def click_desktop(self):
        self.wrap.click_element(home.desktop)
        time.sleep(2)










