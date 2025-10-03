@echo off
REM Script batch para iniciar o servidor HTML
REM Uso: html_server.bat [pasta] [porta]

if "%1"=="" (
    echo Iniciando servidor na pasta atual...
    python html_server.py
) else if "%2"=="" (
    echo Iniciando servidor na pasta "%1"...
    python html_server.py "%1"
) else (
    echo Iniciando servidor na pasta "%1" na porta %2...
    python html_server.py "%1" %2
)

pause