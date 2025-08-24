#!/usr/bin/env python3
"""
Script para ejecutar tests con pytest desde el entorno virtual
"""

import sys
import subprocess
import os
from pathlib import Path

def run_pytest():
    """Ejecutar pytest desde el entorno virtual"""
    
    # Obtener la ruta del entorno virtual
    project_path = Path.cwd()
    venv_path = project_path / "venv"
    
    # Determinar la ruta de pytest según el sistema operativo
    if os.name == 'nt':  # Windows
        pytest_path = venv_path / "Scripts" / "pytest.exe"
    else:  # Unix/Linux/Mac
        pytest_path = venv_path / "bin" / "pytest"
    
    # Verificar que pytest existe
    if not pytest_path.exists():
        print(f"Error: pytest no encontrado en {pytest_path}")
        print("Ejecuta primero: python enviroment.py")
        return False
    
    # Argumentos por defecto para pytest
    args = [
        str(pytest_path),
        "--html=reports/report.html",
        "--self-contained-html",
        "-v",
        "--tb=short"
    ]
    
    # Agregar argumentos adicionales si se proporcionan
    if len(sys.argv) > 1:
        args.extend(sys.argv[1:])
    
    print(f"Ejecutando: {' '.join(args)}")
    print("=" * 60)
    
    try:
        # Ejecutar pytest
        result = subprocess.run(args, check=True)
        print("\nTests completados exitosamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\nError ejecutando tests: {e}")
        return False
    except KeyboardInterrupt:
        print("\nTests interrumpidos por el usuario")
        return False

def run_specific_test(test_file):
    """Ejecutar un test específico"""
    if not test_file.endswith('.py'):
        test_file += '.py'
    
    test_path = Path(test_file)
    if not test_path.exists():
        print(f"Archivo de test no encontrado: {test_file}")
        return False
    
    print(f"Ejecutando test específico: {test_file}")
    return run_pytest()

def main():
    """Función principal"""
    print("EJECUTOR DE TESTS PYTEST")
    print("=" * 40)
    
    # Verificar si se proporcionó un archivo específico
    if len(sys.argv) > 1 and not sys.argv[1].startswith('-'):
        test_file = sys.argv[1]
        success = run_specific_test(test_file)
    else:
        success = run_pytest()
    
    if success:
        print("\nReporte HTML generado en: reports/report.html")
        print("Abrir el navegador para ver los resultados")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
