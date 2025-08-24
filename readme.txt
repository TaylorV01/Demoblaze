# DemoBlaze Selenium Test Automation

Proyecto de automatización de pruebas E2E para DemoBlaze usando Selenium WebDriver y Python.

## Configuración Rápida

### 1. Configurar el entorno automáticamente
```bash
python enviroment.py
```

### 2. Ejecutar tests

#### Opción A: Test principal 
```bash
python demoblaze_test.py
```

#### Opción B: Tests con pytest
```bash
python run_tests.py
```


## Estructura del Proyecto

```
demoblaze-selenium-test/
├── demoblaze_test.py          # Test principal (flujo completo)
├── run_tests.py              # Ejecutor de pytest
├── enviroment.py             # Configuración automática del entorno
├── requirements.txt          # Dependencias del proyecto
├── tests/
│   └── test_demoblaze.py     # Tests con pytest
├── pages/                    # Page Objects (futuro)
├── utils/                    # Utilidades (futuro)
├── reports/                  # Reportes HTML
├── screenshots/              # Capturas de pantalla
└── data/                     # Datos de prueba (futuro)
```

## Dependencias Principales

- **selenium**: Automatización web
- **webdriver-manager**: Gestión automática de drivers
- **pytest**: Framework de testing
- **pytest-html**: Generación de reportes HTML

## Reportes

Los reportes HTML se generan automáticamente en:
- `reports/report.html` - Reporte detallado de pytest

## Comandos Útiles

### Activar entorno virtual
```bash
.\venv\Scripts\activate.bat
```

### Verificar instalación
```bash
python verify_setup.py
```

### Ejecutar test específico
```bash
python run_tests.py tests/test_demoblaze.py
```

### Ejecutar con opciones personalizadas
```bash
python run_tests.py -k "test_homepage" --html=reports/custom_report.html
```

## Solución de Problemas

### Error: "pytest no se reconoce"
- **Solución**: Usar `python run_tests.py` en lugar de `pytest` directamente
- **Alternativa**: Usar `.\venv\Scripts\pytest.exe`

### Error: "selenium no se puede importar"
- **Solución**: Ejecutar `python enviroment.py` para reinstalar dependencias

### Error: ChromeDriver no encontrado
- **Solución**: webdriver-manager se encarga automáticamente de la descarga

## Notas

- El entorno virtual se crea automáticamente en la carpeta `venv/`
- Los tests incluyen logging detallado para debugging
- Las capturas de pantalla se guardan automáticamente en caso de error
- El proyecto está configurado para Windows, pero es compatible con otros sistemas
