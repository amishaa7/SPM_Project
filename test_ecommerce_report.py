import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

class MiniEcommerceTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Setup ChromeDriver with exact path
        service = Service("C:/Users/basne/Downloads/chromedriver-win64/chromedriver-win64/chromedriver.exe")
        cls.driver = webdriver.Chrome(service=service)

        cls.driver.get("file:///C:/Users/basne/Documents/mini-ecommerce/index.html")
        cls.driver.maximize_window()
        time.sleep(1)

    def test_homepage_title(self):
        expected_title = "Mini E-commerce"
        self.assertEqual(self.driver.title, expected_title)

    def test_header_exists(self):
        header = self.driver.find_element(By.TAG_NAME, "h1")
        self.assertTrue(header.is_displayed())

    def test_search_input_exists(self):
        search_input = self.driver.find_element(By.ID, "search-input")
        self.assertTrue(search_input.is_displayed())

    def test_product_displayed(self):
        time.sleep(2)
        product = self.driver.find_element(By.CLASS_NAME, "product-card")
        self.assertTrue(product.is_displayed())

    def test_cart_navigation(self):
        cart_link = self.driver.find_element(By.LINK_TEXT, "🛒 Cart")
        cart_link.click()
        time.sleep(2)
        self.assertEqual(self.driver.title, "Shopping Cart")

    @classmethod
    def tearDownClass(cls):
        time.sleep(1)
        cls.driver.quit()


if __name__ == "__main__":
    # Run tests and show output in console
    unittest.main(verbosity=2)
