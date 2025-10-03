@echo off
echo =====================================
echo 🌐 HTML SERVER - SETUP DO PROJETO
echo =====================================
echo.

REM Verifica se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado!
    echo    Por favor, instale Python 3.x primeiro
    echo    Download: https://python.org/downloads
    echo.
    pause
    exit /b 1
)

echo ✅ Python encontrado:
python --version

echo.
echo 📁 Estrutura do projeto:
echo ├── html_server.py    - Script principal
echo ├── html_server.bat   - Launcher Windows  
echo ├── README.md         - Documentação
echo └── test_html/        - Exemplos HTML
echo.

echo 🚀 Teste rápido disponível:
echo    Execute: python html_server.py test_html
echo.

echo 📖 Para ver todas as opções:
echo    Execute: python html_server.py --help
echo.

echo ✅ Projeto pronto para uso!
echo.
pause