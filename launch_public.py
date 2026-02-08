#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Запуск приложения с публичным доступом через ngrok
Позволяет открыть приложение с любого устройства через интернет
"""
import sys
import subprocess
import time
import socket
import webbrowser

def get_local_ip():
    """Получает локальный IP адрес"""
    try:
        # Подключаемся к внешнему серверу чтобы узнать свой IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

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

def start_with_ngrok():
    """Запускает приложение с ngrok для публичного доступа"""
    print("\n" + "=" * 60)
    print("🌐 Запуск с публичным доступом (ngrok)")
    print("=" * 60)
    print("\n📱 Приложение будет доступно по ссылке ngrok")
    print("   Эту ссылку можно открыть с любого устройства!")
    print("\n⏳ Запуск через 3 секунды...\n")
    time.sleep(3)
    
    # Проверяем ngrok
    if not check_and_install_package('pyngrok'):
        print("\n❌ Не удалось установить pyngrok")
        print("   Попробуйте установить вручную: pip install pyngrok")
        return False
    
    try:
        from pyngrok import ngrok
        
        # Запускаем Streamlit в фоне
        print("🚀 Запускаем Streamlit...")
        streamlit_process = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app.py", "--server.headless", "true"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        time.sleep(3)  # Ждем запуска Streamlit
        
        # Создаем туннель ngrok
        print("🌐 Создаем публичный туннель...")
        public_url = ngrok.connect(8501)
        
        print("\n" + "=" * 60)
        print("✅ ПРИЛОЖЕНИЕ ЗАПУЩЕНО!")
        print("=" * 60)
        print(f"\n🌐 Публичная ссылка: {public_url.public_url}")
        print(f"📱 Откройте эту ссылку на телефоне или любом устройстве!")
        print(f"\n💡 Локальный доступ: http://localhost:8501")
        print(f"💡 Сеть: http://{get_local_ip()}:8501")
        print("\n⏸️  Для остановки нажмите Ctrl+C\n")
        
        # Открываем в браузере
        try:
            webbrowser.open(public_url.public_url)
        except:
            pass
        
        # Ждем завершения
        try:
            streamlit_process.wait()
        except KeyboardInterrupt:
            print("\n\n🛑 Останавливаем приложение...")
            streamlit_process.terminate()
            ngrok.kill()
            print("👋 Приложение остановлено!")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        print("\n💡 Альтернатива: используйте локальный доступ")
        print(f"   Откройте на телефоне: http://{get_local_ip()}:8501")
        print("   (Убедитесь, что телефон в той же Wi-Fi сети)")
        return False

def start_local_network():
    """Запускает приложение с доступом в локальной сети"""
    local_ip = get_local_ip()
    
    print("\n" + "=" * 60)
    print("🌐 Запуск с доступом в локальной сети")
    print("=" * 60)
    print(f"\n📱 Локальный IP: {local_ip}")
    print(f"💡 Откройте на телефоне: http://{local_ip}:8501")
    print("   (Убедитесь, что телефон в той же Wi-Fi сети)")
    print("\n⏳ Запуск через 3 секунды...\n")
    time.sleep(3)
    
    try:
        # Запускаем Streamlit с доступом из сети
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.address", "0.0.0.0",  # Доступ из сети
            "--server.port", "8501"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Приложение остановлено!")

def main():
    print("=" * 60)
    print("🚀 English Learning App - Публичный запуск")
    print("=" * 60)
    print()
    
    # Проверяем Python
    print(f"🐍 Python версия: {sys.version}")
    print()
    
    # Проверяем зависимости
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
    print("📱 ВЫБЕРИТЕ СПОСОБ ДОСТУПА")
    print("=" * 60)
    print("\n1. 🌐 Публичный доступ через ngrok (интернет)")
    print("   → Можно открыть с любого устройства в мире")
    print("   → Требует установку ngrok")
    print()
    print("2. 🏠 Локальная сеть (Wi-Fi)")
    print("   → Можно открыть с устройств в той же Wi-Fi сети")
    print("   → Не требует дополнительных программ")
    print()
    
    choice = input("Выберите вариант (1 или 2): ").strip()
    
    if choice == "1":
        if not start_with_ngrok():
            print("\n💡 Переключаемся на локальный доступ...")
            time.sleep(2)
            start_local_network()
    else:
        start_local_network()

if __name__ == "__main__":
    main()
