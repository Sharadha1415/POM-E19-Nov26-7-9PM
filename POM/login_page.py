import time
from utilities.generic_utilities import Wrapper
from object_repository.loginpage_locators import LoginPageLocators

log = LoginPageLocators()

class LoginPage:

    def __init__(self, driver):
        self.driver = driver        ## self.driver = driver
        self.wrap = Wrapper(driver)

    def login(self, email, pwd):
        self.wrap.enter_data(log.email, email)
        self.wrap.enter_data(log.pwd, pwd)
        self.wrap.click_element(log.login_btn)
        time.sleep(2)

    def verify_unsuccesfull_login(self):
        self.wrap.ele_visibility(log.login_error_msg)



































