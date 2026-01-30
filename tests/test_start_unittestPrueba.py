import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class FindByIdName(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.get("https://ferchov15.github.io/PaginaPruebas/")

    def test_id_name(self):
        elemento = self.driver.find_element(By.ID, "noImportante")
        self.assertIsNotNone(elemento)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
