@echo off
echo =====================================
echo STZ LAUNCHER - Mega Drive Launcher
echo =====================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python nao encontrado!
    echo Por favor, instale o Python 3.7 ou superior
    echo Download: https://www.python.org/downloads/
    pause
    exit /b
)

REM Verificar se CustomTkinter está instalado
python -c "import customtkinter" >nul 2>&1
if errorlevel 1 (
    echo Instalando dependencias necessarias...
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ERRO: Falha ao instalar dependencias
        echo Tente executar manualmente: pip install customtkinter
        pause
        exit /b
    )
)

echo Iniciando launcher...
echo.
python launcher_moderno.py

if errorlevel 1 (
    echo.
    echo ERRO: Falha ao executar o launcher
    pause
)
