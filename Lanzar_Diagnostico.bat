@echo off
title Iniciando Sistema de Diagnosis Automotriz...
color 0B

echo ===================================================
echo   INICIANDO MOTOR DE INFERENCIA Y BASE DE DATOS
echo ===================================================
echo.
echo [1/2] Despertando el motor de IA local (Ollama)...
start /b ollama serve >nul 2>&1
timeout /t 3 /nobreak > nul

echo [2/2] Activando entorno Anaconda y lanzando la app...
echo.

:: 1. Encendemos el motor de Anaconda de forma oficial
call "C:\Users\aleja\anaconda3\Scripts\activate.bat" "C:\Users\aleja\anaconda3"

:: 2. Ahora sí, ejecutamos tu código con todas las librerías conectadas
python appDiagnostico.py

:: 3. TRUCO DEFINITIVO: Esto obliga a la consola a quedarse abierta pase lo que pase
cmd /k