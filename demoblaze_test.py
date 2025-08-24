import time
import unittest
from selenium import webdriver
from pathlib import Path
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

# Configuración de logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DemoBlazeShoppingTest(unittest.TestCase):
    
    def setUp(self):
        "Configuración inicial del test"
        # Configurar opciones de Chrome
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        
        # Inicializar el driver
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(10)
        self.wait = WebDriverWait(self.driver, 15)
        
        # URL base
        self.base_url = "https://www.demoblaze.com/"
        
        logger.info("Configuración inicial completada")
    
    def tearDown(self):
        "Limpieza después del test"
        if self.driver:
            self.driver.quit()
        logger.info("Test finalizado y driver cerrado")
    
    def test_complete_shopping_flow(self):
        "Test principal que ejecuta el flujo completo de compra"
        try:
            # 1.- Navegar a la página principal
            self.navigate_to_homepage()
            
            # 2.- Agregar productos al carrito
            self.add_products_to_cart()
            
            # 3.- Visualizar el carrito
            self.view_cart()
            
            # 4.- Completar el formulario de compra
            self.complete_purchase_form()
            
            # 5.- Finalizar la compra
            self.finalize_purchase()
            
            logger.info(" Flujo de compra completado exitosamente")
            
        except Exception as e:
            logger.error(f" Error en el flujo de compra: {str(e)}")
            self.take_screenshot("error_screenshot")
            raise
    
    def navigate_to_homepage(self):
        "Navegar a la página principal de DemoBlaze"
        logger.info("Navegando a la página principal...")
        self.driver.get(self.base_url)
        
        # Verificar que la página se cargó correctamente
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "navbar-brand")))
        assert "STORE" in self.driver.title or "PRODUCT STORE" in self.driver.title
        logger.info(" Página principal cargada correctamente")
    
    def add_products_to_cart(self):
        "Agregar dos productos al carrito"
        products_to_add = [
            {"name": "Samsung galaxy s6", "category": "Phones"},
            {"name": "Nokia lumia 1520", "category": "Phones"}
        ]
        
        for product in products_to_add:
            self.add_single_product_to_cart(product["name"])
            time.sleep(2)  # Tiempo de espera entre productos
    
    def add_single_product_to_cart(self, product_name):
        "Agregar un producto específico al carrito"
        logger.info(f"Agregando producto: {product_name}")
        
        try:
            # Navegar de vuelta a la página principal 
            self.driver.get(self.base_url)
            time.sleep(2)
            
            # Buscar el producto por nombre
            product_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, product_name))
            )
            product_link.click()
            
            # Esperar a que la página del producto se cargue
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "name")))
            
            # Hacer clic en "Add to cart"
            add_to_cart_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[@onclick='addToCart(2)' or @onclick='addToCart(1)' or contains(@onclick, 'addToCart')]"))
            )
            add_to_cart_btn.click()
            
            # Manejar la alerta de confirmación
            try:
                alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
                alert_text = alert.text
                alert.accept()
                logger.info(f" Producto agregado: {alert_text}")
            except TimeoutException:
                logger.warning("No se detectó alerta de confirmación")
            
        except Exception as e:
            logger.error(f" Error agregando producto {product_name}: {str(e)}")
            raise
    
    def view_cart(self):
        "Visualizar el contenido del carrito"
        logger.info("Visualizando el carrito...")
        
        # Hacer clic en el enlace del carrito
        cart_link = self.wait.until(
            EC.element_to_be_clickable((By.ID, "cartur"))
        )
        cart_link.click()
        
        # Esperar a que la página del carrito se cargue
        self.wait.until(EC.presence_of_element_located((By.ID, "tbodyid")))
        
        # Verificar que hay productos en el carrito
        cart_items = self.driver.find_elements(By.XPATH, "//tr[@class='success']")
        assert len(cart_items) > 0, "El carrito está vacío"
        
        logger.info(f" Carrito visualizado con {len(cart_items)} productos")
    
    def complete_purchase_form(self):
        "Completar el formulario de compra"
        logger.info(" Completando formulario de compra...")
        
        # Hacer clic en "Place Order"
        place_order_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@data-target='#orderModal']"))
        )
        place_order_btn.click()
        
        # Esperar a que aparezca el modal de compra
        self.wait.until(EC.presence_of_element_located((By.ID, "orderModal")))
        
        # Completar los campos del formulario
        form_data = {
            "name": "Fidel Viscaino",
            "country": "Ecuador",
            "city": "Quito",
            "card": "4111111111111111",
            "month": "12",
            "year": "2025"
        }
        
        for field_id, value in form_data.items():
            field = self.wait.until(EC.presence_of_element_located((By.ID, field_id)))
            field.clear()
            field.send_keys(value)
            time.sleep(0.5)
        
        logger.info("Formulario de compra completado")
    
    def finalize_purchase(self):
        "Finalizar la compra"
        logger.info("Finalizando la compra...")
        
        # Hacer clic en "Purchase"
        purchase_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@onclick='purchaseOrder()']"))
        )
        purchase_btn.click()
        
        # Esperar el mensaje de confirmación
        try:
            confirmation = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//div[@class='sweet-alert  showSweetAlert visible']"))
            )
            
            # Verificar que aparece el mensaje de éxito
            success_text = self.driver.find_element(By.XPATH, "//h2[contains(text(), 'Thank you for your purchase!')]")
            assert success_text.is_displayed(), "No se mostró el mensaje de confirmación"
            
            # Hacer clic en OK para cerrar la confirmación
            ok_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[@class='confirm btn btn-lg btn-primary']"))
            )
            ok_button.click()
            
            logger.info("Compra finalizada exitosamente")
            
        except Exception as e:
            logger.error(f"Error finalizando la compra: {str(e)}")
            raise
    
    def take_screenshot(self, name):
        "Tomar captura de pantalla para debugging"
        try:
            # Crear directorio de screenshots si no existe
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)
            
            # Generar nombre único con timestamp
            timestamp = int(time.time())
            screenshot_name = f"{name}_{timestamp}.png"
            screenshot_path = screenshots_dir / screenshot_name
            
            # Tomar la captura de pantalla
            self.driver.save_screenshot(str(screenshot_path))
            logger.info(f"Captura de pantalla guardada: {screenshot_path}")
            
            return str(screenshot_path)
        except Exception as e:
            logger.error(f"Error tomando captura: {str(e)}")
            return None

# Clase para ejecutar múltiples pruebas
class DemoBlazeTestSuite:
    
    @staticmethod
    def run_all_tests():
        "Ejecutar todos los tests"
        suite = unittest.TestSuite()
        suite.addTest(DemoBlazeShoppingTest('test_complete_shopping_flow'))
        
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        return result.wasSuccessful()

# Función principal para ejecutar los tests
def main():
    logger.info("Iniciando pruebas automatizadas de DemoBlaze")
    
    # Ejecutar los tests
    success = DemoBlazeTestSuite.run_all_tests()
    
    if success:
        logger.info("Todas las pruebas pasaron exitosamente")
    else:
        logger.error("Algunas pruebas fallaron")

if __name__ == "__main__":
    main()