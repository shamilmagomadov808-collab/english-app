#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Простой скрипт для запуска English Learning App
"""
import sys
import subprocess

def check_and_install_package(package_name):
    """Проверяет и устанавливает пакет если нужно"""
    try:
        __import__(package_name)
        print(f"✅ {package_name} уже установлен")
        return True
    except ImportError:
        print(f"📦 Устанавливаем {package_name}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package_name], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"✅ {package_name} установлен успешно")
            return True
        except subprocess.CalledProcessError:
            print(f"❌ Ошибка установки {package_name}")
            return False

def main():
    print("=" * 60)
    print("🚀 English Learning App - Запуск")
    print("=" * 60)
    print()
    
    # Проверяем Python
    print(f"🐍 Python версия: {sys.version}")
    print()
    
    # Проверяем и устанавливаем зависимости
    packages = {
        'streamlit': 'streamlit',
        'pandas': 'pandas', 
        'plotly': 'plotly'
    }
    
    all_ok = True
    for module, package in packages.items():
        if not check_and_install_package(module):
            all_ok = False
    
    if not all_ok:
        print("\n❌ Не удалось установить все зависимости!")
        input("\nНажмите Enter для выхода...")
        return
    
    print("\n" + "=" * 60)
    print("🌐 Запускаем приложение...")
    print("=" * 60)
    print("\n📱 Приложение откроется в браузере автоматически")
    print("   Если нет - откройте: http://localhost:8501")
    print("\n⏸️  Для остановки нажмите Ctrl+C\n")
    
    try:
        # Запускаем Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n\n👋 Приложение остановлено!")
    except Exception as e:
        print(f"\n❌ Ошибка запуска: {e}")
        input("\nНажмите Enter для выхода...")

if __name__ == "__main__":
    main()
