@echo off
chcp 65001 >nul
echo.
echo ========================================
echo   Запуск English Learning App
echo ========================================
echo.
echo Пожалуйста, подождите...
echo.
python launch.py
if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo   ОШИБКА ЗАПУСКА
    echo ========================================
    echo.
    echo Попробуйте запустить вручную:
    echo   streamlit run app.py
    echo.
    pause
)
