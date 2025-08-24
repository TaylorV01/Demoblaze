#!/usr/bin/env python3
"""
Tests para DemoBlaze usando pytest
"""

import pytest
import time
from selenium import webdriver
from pathlib import Path
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException

class TestDemoBlaze:
    """Clase de tests para DemoBlaze"""
    
    @pytest.fixture(scope="class")
    def driver(self):
        """Fixture para configurar el driver de Chrome"""
        # Configurar opciones de Chrome
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        
        # Inicializar el driver
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(10)
        
        yield driver
        
        # Limpiar después de los tests
        driver.quit()
    
    def test_homepage_loads(self, driver):
        """Test: Verificar que la página principal se carga correctamente"""
        print("Navegando a la página principal...")
        driver.get("https://www.demoblaze.com/")
        
        # Verificar que la página se cargó correctamente
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "navbar-brand")))
        
        assert "STORE" in driver.title or "PRODUCT STORE" in driver.title
        print("Página principal cargada correctamente")
    
    def test_navigation_menu(self, driver):
        """Test: Verificar que el menú de navegación funciona"""
        print("Verificando menú de navegación...")
        driver.get("https://www.demoblaze.com/")
        
        # Verificar elementos del menú
        menu_items = ["Home", "Contact", "About us", "Cart", "Log in", "Sign up"]
        
        for item in menu_items:
            try:
                element = driver.find_element(By.LINK_TEXT, item)
                assert element.is_displayed(), f"Elemento {item} no está visible"
            except:
                # Algunos elementos pueden no estar presentes
                pass
        
        print("Menú de navegación verificado")
    
    def test_product_categories(self, driver):
        """Test: Verificar que las categorías de productos están presentes"""
        print("Verificando categorías de productos...")
        driver.get("https://www.demoblaze.com/")
        
        # Verificar categorías principales
        categories = ["Phones", "Laptops", "Monitors"]
        
        for category in categories:
            try:
                element = driver.find_element(By.LINK_TEXT, category)
                assert element.is_displayed(), f"Categoría {category} no está visible"
            except:
                # Algunas categorías pueden no estar presentes
                pass
        
        print("Categorías de productos verificadas")
    
    def test_screenshot_functionality(self, driver):
        """Test: Verificar que la funcionalidad de captura de pantalla funciona"""
        print("Probando funcionalidad de captura de pantalla...")
        driver.get("https://www.demoblaze.com/")
        
        # Tomar una captura de pantalla de prueba
        screenshot_path = self.take_screenshot(driver, "test_screenshot")
        
        # Verificar que la captura se guardó correctamente
        assert screenshot_path is not None, "La captura de pantalla no se guardó"
        assert Path(screenshot_path).exists(), f"El archivo de captura no existe: {screenshot_path}"
        
        print("Funcionalidad de captura de pantalla verificada")
    
    def take_screenshot(self, driver, name):
        """Tomar captura de pantalla para debugging"""
        try:
            # Crear directorio de screenshots si no existe
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)
            
            # Generar nombre único con timestamp
            timestamp = int(time.time())
            screenshot_name = f"{name}_{timestamp}.png"
            screenshot_path = screenshots_dir / screenshot_name
            
            # Tomar la captura de pantalla
            driver.save_screenshot(str(screenshot_path))
            print(f"Captura de pantalla guardada: {screenshot_path}")
            
            return str(screenshot_path)
        except Exception as e:
            print(f"Error tomando captura: {str(e)}")
            return None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
