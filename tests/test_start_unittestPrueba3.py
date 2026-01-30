import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class FindByIdName(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.get("https://ferchov15.github.io/PaginaPruebas/")

    def testClass(self):
        elemento = self.driver.find_element(By.CLASS_NAME, "rojo")

        if elemento is not None:
            print("El elemento by CLASS NAME rojo fue encontrado")

        self.assertIsNotNone(elemento)

    def testLink(self):
        elemento = self.driver.find_element(By.LINK_TEXT, "Pagina 2")

        if elemento is not None:
            print("El elemento by LINK TEST Pagina 2 fue encontrado")

            liga = elemento.get_attribute("href")
            print(liga)

        self.assertIsNotNone(elemento)

    def testLinkParcial(self):
        elemento = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Pagina")

        if elemento is not None:
            print("El elemento by PARTIAL LINK NAME fue encontrado")

            liga = elemento.get_attribute("href")
            print(liga)

        self.assertIsNotNone(elemento)

    def test_find_elements_by_tag(self):
        self.driver.get("https://ferchov15.github.io/PaginaPruebas/")

        elementos = self.driver.find_elements(By.TAG_NAME, "a")

        print(f"Total de links encontrados: {len(elementos)}")

        for e in elementos:
            print(e.text)

        self.assertGreater(len(elementos), 0)


    def test_find_elements_by_class(self):
        elementos = self.driver.find_elements(By.CLASS_NAME, "rojo")

        print(f"Total elementos clase rojo: {len(elementos)}")

        for e in elementos:
            print(e.text)

        self.assertGreater(len(elementos), 0)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
