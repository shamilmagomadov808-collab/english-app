@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    English Learning App - Запуск
echo ========================================
echo.

echo 🐍 Проверяем Python...
python --version
if %errorlevel% neq 0 (
    echo.
    echo ❌ ОШИБКА: Python не установлен!
    echo.
    echo 📥 Скачайте и установите Python:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo ✅ Python найден!
echo.

echo 📦 Устанавливаем зависимости...
pip install streamlit pandas plotly
if %errorlevel% neq 0 (
    echo.
    echo ❌ ОШИБКА: Не удалось установить зависимости!
    echo.
    pause
    exit /b 1
)

echo ✅ Зависимости установлены!
echo.

echo ========================================
echo    🚀 Запускаем приложение...
echo ========================================
echo.
echo 📱 ВАЖНО: 
echo 1. Приложение откроется в браузере
echo 2. Для мобильного устройства:
echo    - Откройте браузер на телефоне
echo    - Введите адрес: http://localhost:8501
echo    - Или отсканируйте QR-код (если есть)
echo.
echo Нажмите любую клавишу для запуска...
pause >nul

echo.
echo 🔄 Запуск Streamlit...
echo.
streamlit run app.py

echo.
echo 👋 Приложение остановлено!
pause
