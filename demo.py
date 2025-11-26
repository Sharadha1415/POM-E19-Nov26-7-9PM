import time

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_ = WebDriverWait(driver, 10)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)
driver.find_element('xpath', '//a[text()="Log in"]').click()
time.sleep(1)
driver.find_element('id', 'Email').send_keys('abc123@gmail.com')
driver.find_element('id', 'Password').send_keys('123456789')
driver.find_element('xpath', '//input[@value="Log in"]').click()
time.sleep(2)

wait_.until(EC.visibility_of_element_located(('xpath', '//span[contains(text(), "Login was unsuccessful")]')))


#######################################################################################################


from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_ = WebDriverWait(driver, 10)
ac = ActionChains(driver)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)
driver.find_element('xpath', '//a[text()="Log in"]').click()
time.sleep(1)
driver.find_element('id', 'Email').send_keys('steve.jobs123@gmail.com')
driver.find_element('id', 'Password').send_keys('stevejobs')
driver.find_element('xpath', '//input[@value="Log in"]').click()
time.sleep(2)

wait_.until(EC.visibility_of_element_located(('xpath', '//a[text()="Log out"]')))

computers = driver.find_element('xpath', '(//a[contains(text(), "Computers")])[1]')
ac.move_to_element(computers).perform()
time.sleep(2)

driver.find_element('xpath', '//a[contains(text(), "Desktops")]').click()
time.sleep(2)

sortby = driver.find_element('xpath' ,'//select[@id="products-orderby"]')
sort_select = Select(sortby)
sort_select.select_by_visible_text('Price: Low to High')
time.sleep(1)

viewas = driver.find_element('xpath', '//select[@id="products-viewmode"]')
view_select = Select(viewas)
view_select.select_by_visible_text('List')

driver.find_element('xpath', '//a[text()="Simple Computer"]').click()
time.sleep(2)

driver.find_element('xpath', '//input[@id="product_attribute_75_5_31_96"]').click()
time.sleep(1)

driver.find_element('xpath', '//input[@id="add-to-cart-button-75"]').click()
time.sleep(2)

driver.find_element('xpath', '//span[@class="close"]').click()
time.sleep(2)

driver.find_element('xpath', '//span[text()="Shopping cart"]').click()
time.sleep(2)

country = driver.find_element('xpath', '//select[@id="CountryId"]')
country_select = Select(country)
country_select.select_by_visible_text('India')
time.sleep(1)
driver.find_element('xpath', '//input[@id="termsofservice"]').click()
time.sleep(2)

driver.find_element('xpath', '//button[contains(text(), "Checkout")]').click()
