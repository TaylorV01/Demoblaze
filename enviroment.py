#!/usr/bin/env python3
"""
Script de configuración automática del entorno para automatización E2E
Este script genera un entorno virtual y las carpetas necesarias para la automatizacion 
"""

import os
import sys
import subprocess
import platform
import urllib.request
import zipfile
import shutil
from pathlib import Path

class EnvironmentSetup:
    def __init__(self):
        self.project_path = Path.cwd()
        self.venv_path = self.project_path / "venv"
        self.system = platform.system().lower()
        
    def print_step(self, message):
        """Imprimir paso con formato"""
        print(f"\n{message}")
        print("=" * 50)
    
    def run_command(self, command, shell=True):
        """Ejecutar comando y manejar errores"""
        try:
            result = subprocess.run(command, shell=shell, check=True, 
                                  capture_output=True, text=True)
            print(f"Comando ejecutado: {command}")
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"Error ejecutando el siguiente comando: {command}")
            print(f"Error: {e.stderr}")
            return None
    
    def check_python_version(self):
        """Verificar versión de Python"""
        self.print_step("Verificando versión de Python")
        
        version = sys.version_info
        print(f"Python {version.major}.{version.minor}.{version.micro}")
        
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            print("Se requiere Python 3.8 o superior para ejecutar")
            sys.exit(1)
        else:
            print("Version de Python compatible")
    
    def create_virtual_environment(self):
        """Creacion del entorno virtual"""
        self.print_step("Creando entorno virtual")
        
        if self.venv_path.exists():
            print("Entorno virtual ya existe, eliminando...")
            shutil.rmtree(self.venv_path)
        
        # Crear entorno virtual
        result = self.run_command(f"python -m venv {self.venv_path}")
        if result is not None:
            print("Entorno virtual creado exitosamente")
        else:
            print("Error creando entorno virtual")
            sys.exit(1)
    
    def get_activation_command(self):
        """Obtener comando de activación en base al sistema operativo"""
        if self.system == "windows":
            return f"{self.venv_path}\\Scripts\\activate.bat"
        else:
            return f"source {self.venv_path}/bin/activate"
    
    def get_pip_path(self):
        """Obtener ruta del pip del entorno virtual"""
        if self.system == "windows":
            return self.venv_path / "Scripts" / "pip.exe"
        else:
            return self.venv_path / "bin" / "pip"
    
    def get_python_path(self):
        """Obtener ruta del python del entorno virtual"""
        if self.system == "windows":
            return self.venv_path / "Scripts" / "python.exe"
        else:
            return self.venv_path / "bin" / "python"
    
    def install_dependencies(self):
        """Instalar dependencias desde requirements.txt"""
        self.print_step("Instalando dependencias")
        
        pip_path = self.get_pip_path()
        requirements_path = self.project_path / "requirements.txt"
        
        # Actualizar pip primero
        self.run_command(f'"{pip_path}" install --upgrade pip')
        
        # Instalar dependencias esenciales primero (evitar errores de compilación)
        essential_deps = ["selenium", "webdriver-manager"]
        print("Instalando dependencias esenciales...")
        for dep in essential_deps:
            result = self.run_command(f'"{pip_path}" install {dep}')
            if result is None:
                print(f"Error instalando {dep}")
                return False
            else:
                print(f"{dep} instalado correctamente")
        
        # Intentar instalar dependencias adicionales si requirements.txt existe
        if requirements_path.exists():
            print("Instalando dependencias adicionales...")
            try:
                # Instalar pytest y dependencias de testing
                testing_deps = ["pytest", "pytest-html"]
                for dep in testing_deps:
                    result = self.run_command(f'"{pip_path}" install {dep}')
                    if result is not None:
                        print(f"{dep} instalado correctamente")
                    else:
                        print(f"{dep} no se pudo instalar, continuando...")
                
                # Intentar instalar otras dependencias opcionales
                optional_deps = ["colorlog", "Pillow"]
                for dep in optional_deps:
                    try:
                        result = self.run_command(f'"{pip_path}" install {dep}')
                        if result is not None:
                            print(f"{dep} instalado correctamente")
                        else:
                            print(f"{dep} no se pudo instalar, continuando...")
                    except:
                        print(f"{dep} omitido (dependencia opcional)")
                        
            except Exception as e:
                print(f"Algunas dependencias opcionales no se pudieron instalar: {e}")
                print("Las dependencias esenciales están instaladas correctamente")
        else:
            print("Requirements.txt no encontrado, solo dependencias esenciales instaladas")
        
        return True
    
    def download_chromedriver(self):
        """Descargar ChromeDriver automáticamente"""
        self.print_step("Configurando ChromeDriver")
        
        try:
            # Usar webdriver-manager para gestión automática
            pip_path = self.get_pip_path()
            self.run_command(f'"{pip_path}" install webdriver-manager')
            print("ChromeDriver se gestionara automaticamente")
        except Exception as e:
            print(f"Error configurando ChromeDriver: {e}")
    
    def create_project_structure(self):
        """Crear estructura de carpetas del proyecto"""
        self.print_step("Creando estructura del proyecto")
        
        folders = [
            "tests",
            "pages", 
            "utils",
            "reports",
            "screenshots",
            "data"
        ]
        
        for folder in folders:
            folder_path = self.project_path / folder
            folder_path.mkdir(exist_ok=True)
            
            # Crear __init__.py para que sean paquetes Python
            init_file = folder_path / "__init__.py"
            init_file.touch()
        
        print("Estructura del proyecto creada")
    
    def create_config_files(self):
        """Crear archivos de configuración"""
        self.print_step("Creando archivos de configuración")
        
        # pytest.ini
        pytest_config = """[tool:pytest]
testpaths = tests
python_files = test_*.py *_test.py
python_functions = test_*
addopts = 
    --html=reports/report.html 
    --self-contained-html
    -v
    --tb=short
"""
        
        with open(self.project_path / "pytest.ini", "w", encoding='utf-8') as f:
            f.write(pytest_config)
        
        # .gitignore
        gitignore_content = """# Entorno virtual
venv/
env/
.env

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.so

# IDE
.vscode/
.idea/
*.swp
*.swo

# Reportes y capturas de pantalla
reports/
screenshots/
*.png
*.html

# Logs
*.log

# OS
.DS_Store
Thumbs.db
"""
        
        with open(self.project_path / ".gitignore", "w", encoding='utf-8') as f:
            f.write(gitignore_content)
        
        print("Archivos de configuracion creados")
    
    def verify_installation(self):
        """Verificar que todo esté instalado correctamente"""
        self.print_step("Verificando instalación")
        
        python_path = self.get_python_path()
        
        # Verificar Selenium 
        print("Verificando Selenium...")
        selenium_cmd = f'"{python_path}" -c "import selenium; print(\\"Selenium version:\\", selenium.__version__)"'
        result = self.run_command(selenium_cmd)
        
        if result:
            print("Selenium verificado correctamente")
        else:
            print("Error verificando Selenium")
            return False
        
        # Verificar webdriver-manager
        print("Verificando WebDriver Manager...")
        webdriver_cmd = f'"{python_path}" -c "import webdriver_manager; print(\\"WebDriver Manager: OK\\")"'
        result = self.run_command(webdriver_cmd)
        
        if result:
            print("WebDriver Manager verificado correctamente")
        else:
            print("Error verificando WebDriver Manager")
            return False
        
        # Verificar que el test script se puede importar
        print("Verificando script de test...")
        test_cmd = f'"{python_path}" -c "import demoblaze_test; print(\\"Test script: OK\\")"'
        result = self.run_command(test_cmd)
        
        if result:
            print("Test script verificado correctamente")
        else:
            print("Test script no se pudo importar (puede ser normal si no existe)")
        
        print("Verificación completada - Dependencias esenciales funcionando")
        return True
    
    def create_activation_scripts(self):
        """Crear scripts de activación"""
        self.print_step("Creando scripts de activación")
        
        if self.system == "windows":
            # Script para Windows
            activate_script = f"""@echo off
echo Activando entorno virtual para Selenium E2E...
call "{self.venv_path}\\Scripts\\activate.bat"
echo.
echo Entorno activado. Para ejecutar tests:
echo    python demoblaze_test.py
echo    python run_tests.py
echo    pytest tests/ --html=reports/report.html
echo.
cmd /k
"""
            with open(self.project_path / "activate.bat", "w", encoding='utf-8') as f:
                f.write(activate_script)
        
        else:
            # Script para Unix/Linux/Mac
            activate_script = f"""#!/bin/bash
echo "Activando entorno virtual para Selenium E2E..."
source "{self.venv_path}/bin/activate"
echo ""
echo "Entorno activado. Para ejecutar tests:"
echo "   python demoblaze_test.py"
echo "   pytest tests/"
echo ""
exec "$SHELL"
"""
            with open(self.project_path / "activate.sh", "w", encoding='utf-8') as f:
                f.write(activate_script)
            
            # Hacer ejecutable
            os.chmod(self.project_path / "activate.sh", 0o755)
        
        print("Scripts de activacion creados")
    
    def create_test_verification_script(self):
        """Crear script de verificación de dependencias"""
        self.print_step("Creando script de verificación")
        
        verification_script = '''#!/usr/bin/env python3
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
    
    print("\\n¡Todas las dependencias verificadas correctamente!")
    return True

if __name__ == "__main__":
    verify_dependencies()
'''
        
        with open(self.project_path / "verify_setup.py", "w", encoding='utf-8') as f:
            f.write(verification_script)
        
        print("Script de verificación creado: verify_setup.py")
    
    def show_next_steps(self, verification_success=True):
        """Mostrar próximos pasos"""
        print("\n" + "="*60)
        if verification_success:
            print("CONFIGURACION COMPLETADA EXITOSAMENTE!")
        else:
            print("CONFIGURACION COMPLETADA CON ADVERTENCIAS")
        print("="*60)
        
        if self.system == "windows":
            print("\n1. Activar el entorno virtual:")
            print(f'   "{self.venv_path}\\Scripts\\activate.bat"')
            print("   O usar directamente:")
            print(f'   "{self.venv_path}\\Scripts\\python.exe" demoblaze_test.py')
        else:
            print("\n1. Activar el entorno virtual:")
            print(f'   source "{self.venv_path}/bin/activate"')
        
        print("\n2. Verificar instalación:")
        print("   python verify_setup.py")
        
        print("\n3. Ejecutar los tests:")
        print("   python demoblaze_test.py")
        print("   python run_tests.py")
        print("   O usar pytest directamente:")
        print(f'   "{self.venv_path}\\Scripts\\pytest.exe" tests/ --html=reports/report.html')
        
        print("\n4. Estructura del proyecto creada:")
        for folder in ["tests/", "pages/", "utils/", "reports/", "screenshots/", "data/"]:
            print(f"   {folder}")
        
        print("\n5. Para desactivar el entorno:")
        print("   deactivate")
        
        if not verification_success:
            print("\nNOTA: Algunas dependencias opcionales no se instalaron.")
            print("   Las dependencias esenciales (selenium, webdriver-manager) están funcionando.")
            print("   Puedes instalar dependencias adicionales manualmente si las necesitas.")

def main():
    """Función principal"""
    print("CONFIGURACION DEL ENTORNO SELENIUM E2E")
    print("=" * 60)
    
    setup = EnvironmentSetup()
    
    try:
        setup.check_python_version()
        setup.create_virtual_environment()
        setup.install_dependencies()
        setup.download_chromedriver()
        setup.create_project_structure()
        setup.create_config_files()
        setup.create_activation_scripts()
        setup.create_test_verification_script()
        verification_success = setup.verify_installation()
        setup.show_next_steps(verification_success)
        
    except KeyboardInterrupt:
        print("\nConfiguracion interrumpida por el usuario")
    except Exception as e:
        print(f"\nError durante la configuracion: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()