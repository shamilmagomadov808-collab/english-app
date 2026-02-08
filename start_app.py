# start_app.py - Запуск Streamlit приложения
import subprocess
import sys
import os
import webbrowser
import time

def check_python():
    """Проверяем версию Python"""
    print("🐍 Проверяем Python...")
    try:
        result = subprocess.run([sys.executable, '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Python найден: {result.stdout.strip()}")
            return True
        else:
            print("❌ Python не найден!")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def install_requirements():
    """Устанавливаем зависимости"""
    print("📦 Проверяем зависимости...")
    
    # Проверяем streamlit
    try:
        import streamlit
        print("✅ Streamlit уже установлен")
    except ImportError:
        print("📦 Устанавливаем Streamlit...")
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'streamlit'], 
                              capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Ошибка установки Streamlit: {result.stderr}")
            return False
        print("✅ Streamlit установлен")
    
    # Проверяем pandas
    try:
        import pandas
        print("✅ Pandas уже установлен")
    except ImportError:
        print("📦 Устанавливаем Pandas...")
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'pandas'], 
                              capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Ошибка установки Pandas: {result.stderr}")
            return False
        print("✅ Pandas установлен")
    
    # Проверяем plotly
    try:
        import plotly
        print("✅ Plotly уже установлен")
    except ImportError:
        print("📦 Устанавливаем Plotly...")
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'plotly'], 
                              capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Ошибка установки Plotly: {result.stderr}")
            return False
        print("✅ Plotly установлен")
    
    return True

def start_streamlit():
    """Запускаем Streamlit приложение"""
    print("\n" + "="*60)
    print("🚀 ЗАПУСК ENGLISH LEARNING APP")
    print("="*60)
    print("\n📱 ВАЖНО:")
    print("1. Приложение откроется в браузере")
    print("2. Для мобильного устройства:")
    print("   - Откройте браузер на телефоне")
    print("   - Введите адрес: http://localhost:8501")
    print("   - Или отсканируйте QR-код (если есть)")
    print("\n⏳ Запуск через 3 секунды...")
    
    time.sleep(3)
    
    try:
        # Запускаем Streamlit
        subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'])
    except KeyboardInterrupt:
        print("\n👋 Приложение остановлено!")

def main():
    print("="*60)
    print("   English Learning App - Запуск")
    print("="*60)
    print()
    
    # Проверяем Python
    if not check_python():
        input("\nНажмите Enter для выхода...")
        return
    
    print()
    
    # Устанавливаем зависимости
    if not install_requirements():
        input("\nНажмите Enter для выхода...")
        return
    
    # Запускаем приложение
    start_streamlit()

if __name__ == "__main__":
    main()
