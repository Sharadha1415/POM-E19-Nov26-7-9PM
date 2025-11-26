from utilities.generic_utilities import Wrapper
from object_repository.cartpage_locators import CartPageLocators

cart = CartPageLocators()

class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def select_country(self, country_name):
        self.wrap.select_element(cart.country, country_name)

    def terms_conditions(self):
        self.wrap.click_element(cart.termsofservice)

    def click_checkout(self):
        self.wrap.click_element(cart.checkout)



























