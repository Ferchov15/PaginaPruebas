import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestFindByIdName(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.get("https://ferchov15.github.io/PaginaPruebas/")

    def test_busqueda_por_id(self):
        elemento = self.driver.find_element(By.ID, "noImportante")
        self.assertIsNotNone(elemento)

    def test_busqueda_por_name(self):
        elemento2 = self.driver.find_element(By.NAME, "ultimo")
        self.assertIsNotNone(elemento2)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
