#!/usr/bin/env python3
"""
Script de verificación de dependencias
"""

def verify_dependencies():
    """Verificar que todas las dependencias estén instaladas"""
    print("Verificando dependencias...")
    
    try:
        import selenium
        print(f"Selenium: {selenium.__version__}")
    except ImportError:
        print("Selenium no está instalado")
        return False
    
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        print("WebDriver Manager: OK")
    except ImportError:
        print("WebDriver Manager no está instalado")
        return False
    
    try:
        import pytest
        print(f"Pytest: {pytest.__version__}")
    except ImportError:
        print("Pytest no está instalado")
        return False
    
    # Test rápido de Selenium
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.get("https://www.google.com")
        driver.quit()
        print("ChromeDriver: Funcionando correctamente")
        
    except Exception as e:
        print(f"Error con ChromeDriver: {e}")
        return False
    
    print("\n¡Todas las dependencias verificadas correctamente!")
    return True

if __name__ == "__main__":
    verify_dependencies()
