@echo off
echo Activando entorno virtual para Selenium E2E...
call "D:\demoblaze-selenium-test\venv\Scripts\activate.bat"
echo.
echo Entorno activado. Para ejecutar tests:
echo    python demoblaze_test.py
echo    pytest tests/
echo.
cmd /k
