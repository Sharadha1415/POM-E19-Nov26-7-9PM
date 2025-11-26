import time

from POM.home_page import HomePage
from POM.login_page import LoginPage
from POM.desktop_page import DesktopPage
from POM.simplecomputer_page import SimpleComputerPage
from POM.cart_page import CartPage
from utilities.excel_utility import read_excel_data


data = read_excel_data(r'C:\Users\Ramya\PycharmProjects\POM-7PM-E19-Nov21\testdata\demowebshop.xlsx', 'Sheet1') ## {'invalid_email': 'abc123@gmail.com', 'invalid_pwd': 123456789.0}

def test_login(setup):          ## setup --> driver
    home = HomePage(setup)
    login_ = LoginPage(setup)
    home.click_login()
    login_.login(data['invalid_email'], data['invalid_pwd'])
    login_.verify_unsuccesfull_login()


def test_buy_simple_computer(setup):
    home = HomePage(setup)
    login_ = LoginPage(setup)
    desktop = DesktopPage(setup)
    simp_comp = SimpleComputerPage(setup)
    cart = CartPage(setup)

    home.click_login()
    login_.login(data['valid_email'], data['valid_pwd'])
    home.verify_succesfull_login()
    home.hover_to_computers()
    home.click_desktop()
    desktop.sort_by(data['sort_by'])
    desktop.view_as(data['view'])
    time.sleep(2)
    desktop.scroll_to_simple_comp()
    desktop.click_on_simple_comp()
    simp_comp.select_processor()
    simp_comp.add_to_cart()
    simp_comp.close_statusbar()
    simp_comp.click_shopping_cart()
    cart.select_country(data['country'])
    cart.terms_conditions()
    cart.click_checkout()



















