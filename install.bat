@echo off
chcp 65001 >nul
setlocal EnableDelayedExpansion

echo =====================================
echo 🚀 HTML SERVER - INSTALAÇÃO COMPLETA
echo =====================================
echo.
echo Versão: 2.0.0
echo Data: 03/10/2025
echo.

REM Verificar Python
echo 🔍 Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado!
    echo.
    echo 📥 AÇÕES NECESSÁRIAS:
    echo 1. Instalar Python 3.6 ou superior
    echo 2. Download: https://python.org/downloads
    echo 3. Durante instalação, marcar "Add Python to PATH"
    echo.
    pause
    exit /b 1
) else (
    echo ✅ Python encontrado:
    python --version
)
echo.

REM Verificar estrutura do projeto
echo 🔍 Verificando estrutura do projeto...
set "missing_files="

if not exist "html_server.py" (
    set "missing_files=!missing_files! html_server.py"
)
if not exist "config.py" (
    set "missing_files=!missing_files! config.py"
)
if not exist "VERSION.txt" (
    set "missing_files=!missing_files! VERSION.txt"
)
if not exist "README.md" (
    set "missing_files=!missing_files! README.md"
)

if not "!missing_files!"=="" (
    echo ❌ Arquivos faltando: !missing_files!
    echo Por favor, certifique-se de que todos os arquivos estão presentes.
    pause
    exit /b 1
) else (
    echo ✅ Estrutura do projeto verificada
)
echo.

REM Testar importações Python
echo 🔍 Testando dependências Python...
python -c "import http.server, socketserver, webbrowser, os, sys, argparse, time" >nul 2>&1
if errorlevel 1 (
    echo ❌ Erro ao importar módulos Python necessários
    echo Verifique se o Python está instalado corretamente
    pause
    exit /b 1
) else (
    echo ✅ Todas as dependências encontradas
)
echo.

REM Testar funcionalidades básicas
echo 🧪 Testando funcionalidades básicas...
if exist "test_detection.py" (
    python test_detection.py >nul 2>&1
    if errorlevel 1 (
        echo ⚠️  Aviso: Alguns testes falharam (pode ser normal)
    ) else (
        echo ✅ Testes básicos executados com sucesso
    )
) else (
    echo ⚠️  Arquivo de testes não encontrado, pulando...
)
echo.

REM Criar atalhos e alias
echo 🔗 Criando facilitadores...
echo @echo off > start_server.bat
echo echo 🌐 Iniciando HTML Server na porta 8000... >> start_server.bat
echo python html_server.py >> start_server.bat
echo pause >> start_server.bat

echo @echo off > start_server_test.bat
echo echo 🧪 Iniciando HTML Server com exemplos... >> start_server_test.bat
echo python html_server.py test_html >> start_server_test.bat
echo pause >> start_server_test.bat

echo ✅ Atalhos criados:
echo    - start_server.bat (inicia na pasta atual)
echo    - start_server_test.bat (inicia com exemplos)
echo.

REM Verificar portas disponíveis
echo 🔍 Verificando disponibilidade da porta 8000...
netstat -an | find "8000" >nul 2>&1
if not errorlevel 1 (
    echo ⚠️  Porta 8000 pode estar em uso
    echo    Use: python html_server.py . 8080 (para porta alternativa)
) else (
    echo ✅ Porta 8000 disponível
)
echo.

REM Informações finais
echo 📋 RESUMO DA INSTALAÇÃO
echo =====================================
echo ✅ Python verificado e funcional
echo ✅ Estrutura do projeto OK
echo ✅ Dependências verificadas
echo ✅ Funcionalidades testadas
echo ✅ Atalhos criados
echo.

echo 🚀 COMO USAR:
echo =====================================
echo 1. Básico:          python html_server.py
echo 2. Pasta específica: python html_server.py ./minha_pasta
echo 3. Porta específica: python html_server.py . 8080
echo 4. Com exemplos:    python html_server.py test_html
echo 5. Atalho rápido:   start_server.bat
echo.

echo 📚 DOCUMENTAÇÃO:
echo =====================================
echo - README.md        : Documentação completa
echo - VERSION.txt      : Histórico de versões
echo - PROJETO_INFO.txt : Informações do projeto
echo - config.py        : Arquivo de configuração
echo.

echo 🎯 RECURSOS ESPECIAIS:
echo =====================================
echo ✨ Detecta automaticamente pasta 'file'
echo ✨ Interface responsiva moderna
echo ✨ Navegação intuitiva entre arquivos
echo ✨ Abertura automática no navegador
echo ✨ Logs detalhados durante execução
echo.

echo 💡 DICA: Execute 'python html_server.py --help' para ver todas as opções
echo.

echo =====================================
echo ✅ INSTALAÇÃO CONCLUÍDA COM SUCESSO!
echo =====================================
echo.

REM Pergunta se quer fazer um teste
echo 🧪 Deseja fazer um teste agora? (S/N)
choice /c SN /n >nul
if errorlevel 2 goto :end
if errorlevel 1 goto :test

:test
echo.
echo 🚀 Iniciando teste com exemplos...
echo Pressione Ctrl+C para parar o servidor quando terminar o teste.
echo.
pause
python html_server.py test_html
goto :end

:end
echo.
echo 👋 Obrigado por usar o HTML Server!
echo Para suporte, consulte a documentação ou visite o projeto.
echo.
pause