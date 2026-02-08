# run.py - Простой запуск приложения
import subprocess
import sys

print("🚀 Запуск English Learning App...")
print("📦 Устанавливаем зависимости...")

# Устанавливаем зависимости
subprocess.run([sys.executable, '-m', 'pip', 'install', 'streamlit', 'pandas', 'plotly'])

print("✅ Зависимости установлены!")
print("🌐 Запуск приложения...")

# Запускаем Streamlit
subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'])
