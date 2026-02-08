# app.py - English Learning App на Streamlit
import streamlit as st
import pandas as pd
import random
import json
import time
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go

# Настройка страницы
st.set_page_config(
    page_title="English Learning App",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS для красивого дизайна
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .main-header h1 {
        color: white;
        font-size: 3rem;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        color: white;
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
    }
    
    .stat-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0.5rem;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: bold;
        color: #667eea;
        margin: 0;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #666;    
        margin: 0.5rem 0 0 0;
    }
    
    .word-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    
    .english-word {
        font-size: 1.8rem;
        font-weight: bold;
        color: #667eea;
        margin: 0;
    }
    
    .russian-word {
        font-size: 1.2rem;
        color: #333;
        margin: 0.5rem 0;
    }
    
    .transcription {
        font-size: 1rem;
        color: #666;
        font-style: italic;
        margin: 0;
    }
    
    .quiz-question {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        margin: 2rem 0;
    }
    
    .quiz-question h2 {
        color: white;
        margin: 0;
    }
    
    .achievement-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        text-align: center;
    }
    
    .achievement-emoji {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .achievement-name {
        font-size: 1.5rem;
        font-weight: bold;
        margin: 0;
    }
    
    .achievement-desc {
        font-size: 1rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
    }
</style>
""", unsafe_allow_html=True)

# Инициализация session state
if 'learned_words' not in st.session_state:
    st.session_state.learned_words = 0
if 'completed_quizzes' not in st.session_state:
    st.session_state.completed_quizzes = 0
if 'streak_days' not in st.session_state:
    st.session_state.streak_days = 0
if 'user_progress' not in st.session_state:
    st.session_state.user_progress = {}
if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'current_quiz' not in st.session_state:
    st.session_state.current_quiz = None
if 'learned_words_list' not in st.session_state:
    st.session_state.learned_words_list = []
if 'word_attempts' not in st.session_state:
    st.session_state.word_attempts = {}
if 'quiz_questions' not in st.session_state:
    st.session_state.quiz_questions = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0

# База данных слов
words_data = {
    'house': [
        {'english': 'house', 'russian': 'дом', 'transcription': 'хаус', 'difficulty': 1},
        {'english': 'room', 'russian': 'комната', 'transcription': 'рум', 'difficulty': 1},
        {'english': 'kitchen', 'russian': 'кухня', 'transcription': 'китчен', 'difficulty': 2},
        {'english': 'bedroom', 'russian': 'спальня', 'transcription': 'бедрум', 'difficulty': 2},
        {'english': 'bathroom', 'russian': 'ванная', 'transcription': 'басрум', 'difficulty': 2},
        {'english': 'living room', 'russian': 'гостиная', 'transcription': 'ливинг рум', 'difficulty': 3},
        {'english': 'garage', 'russian': 'гараж', 'transcription': 'гэраж', 'difficulty': 2},
        {'english': 'garden', 'russian': 'сад', 'transcription': 'гарден', 'difficulty': 2},
        {'english': 'door', 'russian': 'дверь', 'transcription': 'дор', 'difficulty': 1},
        {'english': 'window', 'russian': 'окно', 'transcription': 'виндоу', 'difficulty': 1},
        {'english': 'floor', 'russian': 'пол', 'transcription': 'флор', 'difficulty': 1},
        {'english': 'ceiling', 'russian': 'потолок', 'transcription': 'силинг', 'difficulty': 2},
        {'english': 'wall', 'russian': 'стена', 'transcription': 'вол', 'difficulty': 1},
        {'english': 'stairs', 'russian': 'лестница', 'transcription': 'стэарс', 'difficulty': 2},
        {'english': 'basement', 'russian': 'подвал', 'transcription': 'бейсмент', 'difficulty': 3},
        {'english': 'attic', 'russian': 'чердак', 'transcription': 'этик', 'difficulty': 2},
        {'english': 'balcony', 'russian': 'балкон', 'transcription': 'бэлкони', 'difficulty': 2},
        {'english': 'fence', 'russian': 'забор', 'transcription': 'фенс', 'difficulty': 1},
        {'english': 'gate', 'russian': 'ворота', 'transcription': 'гейт', 'difficulty': 1},
        {'english': 'roof', 'russian': 'крыша', 'transcription': 'руф', 'difficulty': 1}
    ],
    'food': [
        {'english': 'apple', 'russian': 'яблоко', 'transcription': 'эпл', 'difficulty': 1},
        {'english': 'bread', 'russian': 'хлеб', 'transcription': 'бред', 'difficulty': 1},
        {'english': 'milk', 'russian': 'молоко', 'transcription': 'милк', 'difficulty': 1},
        {'english': 'water', 'russian': 'вода', 'transcription': 'вотер', 'difficulty': 1},
        {'english': 'coffee', 'russian': 'кофе', 'transcription': 'кофи', 'difficulty': 1},
        {'english': 'tea', 'russian': 'чай', 'transcription': 'ти', 'difficulty': 1},
        {'english': 'meat', 'russian': 'мясо', 'transcription': 'мит', 'difficulty': 1},
        {'english': 'fish', 'russian': 'рыба', 'transcription': 'фиш', 'difficulty': 1},
        {'english': 'chicken', 'russian': 'курица', 'transcription': 'чикен', 'difficulty': 2},
        {'english': 'vegetables', 'russian': 'овощи', 'transcription': 'веджитеблс', 'difficulty': 2},
        {'english': 'fruits', 'russian': 'фрукты', 'transcription': 'фрутс', 'difficulty': 2},
        {'english': 'rice', 'russian': 'рис', 'transcription': 'райс', 'difficulty': 1},
        {'english': 'pasta', 'russian': 'макароны', 'transcription': 'паста', 'difficulty': 2},
        {'english': 'pizza', 'russian': 'пицца', 'transcription': 'питса', 'difficulty': 1},
        {'english': 'sandwich', 'russian': 'бутерброд', 'transcription': 'сэндвич', 'difficulty': 2},
        {'english': 'soup', 'russian': 'суп', 'transcription': 'суп', 'difficulty': 1},
        {'english': 'salad', 'russian': 'салат', 'transcription': 'сэлэд', 'difficulty': 1},
        {'english': 'cheese', 'russian': 'сыр', 'transcription': 'чиз', 'difficulty': 1},
        {'english': 'butter', 'russian': 'масло', 'transcription': 'батер', 'difficulty': 1},
        {'english': 'sugar', 'russian': 'сахар', 'transcription': 'шугар', 'difficulty': 1},
        {'english': 'salt', 'russian': 'соль', 'transcription': 'солт', 'difficulty': 1},
        {'english': 'pepper', 'russian': 'перец', 'transcription': 'пепер', 'difficulty': 1},
        {'english': 'orange', 'russian': 'апельсин', 'transcription': 'орендж', 'difficulty': 1},
        {'english': 'banana', 'russian': 'банан', 'transcription': 'бэнана', 'difficulty': 1},
        {'english': 'grape', 'russian': 'виноград', 'transcription': 'грейп', 'difficulty': 1}
    ],
    'clothes': [
        {'english': 'shirt', 'russian': 'рубашка', 'transcription': 'шерт', 'difficulty': 1},
        {'english': 'pants', 'russian': 'брюки', 'transcription': 'пантс', 'difficulty': 1},
        {'english': 'shoes', 'russian': 'обувь', 'transcription': 'шуз', 'difficulty': 1},
        {'english': 'hat', 'russian': 'шляпа', 'transcription': 'хэт', 'difficulty': 1},
        {'english': 'dress', 'russian': 'платье', 'transcription': 'дрес', 'difficulty': 1},
        {'english': 'jacket', 'russian': 'куртка', 'transcription': 'джэкит', 'difficulty': 2},
        {'english': 'sweater', 'russian': 'свитер', 'transcription': 'светер', 'difficulty': 2},
        {'english': 'skirt', 'russian': 'юбка', 'transcription': 'скерт', 'difficulty': 1},
        {'english': 'socks', 'russian': 'носки', 'transcription': 'сокс', 'difficulty': 1},
        {'english': 'gloves', 'russian': 'перчатки', 'transcription': 'главс', 'difficulty': 2},
        {'english': 'coat', 'russian': 'пальто', 'transcription': 'коут', 'difficulty': 2},
        {'english': 'tie', 'russian': 'галстук', 'transcription': 'тай', 'difficulty': 2},
        {'english': 'belt', 'russian': 'ремень', 'transcription': 'белт', 'difficulty': 2},
        {'english': 'watch', 'russian': 'часы', 'transcription': 'воч', 'difficulty': 1},
        {'english': 'glasses', 'russian': 'очки', 'transcription': 'гласес', 'difficulty': 2},
        {'english': 'scarf', 'russian': 'шарф', 'transcription': 'скарф', 'difficulty': 1},
        {'english': 'boots', 'russian': 'сапоги', 'transcription': 'бутс', 'difficulty': 1},
        {'english': 'sneakers', 'russian': 'кроссовки', 'transcription': 'сникерс', 'difficulty': 2},
        {'english': 'underwear', 'russian': 'нижнее белье', 'transcription': 'андервэар', 'difficulty': 3},
        {'english': 'pajamas', 'russian': 'пижама', 'transcription': 'пэджамас', 'difficulty': 2}
    ],
    'transport': [
        {'english': 'car', 'russian': 'машина', 'transcription': 'кар', 'difficulty': 1},
        {'english': 'bus', 'russian': 'автобус', 'transcription': 'бас', 'difficulty': 1},
        {'english': 'train', 'russian': 'поезд', 'transcription': 'трейн', 'difficulty': 1},
        {'english': 'plane', 'russian': 'самолет', 'transcription': 'плейн', 'difficulty': 1},
        {'english': 'bicycle', 'russian': 'велосипед', 'transcription': 'байсикл', 'difficulty': 2},
        {'english': 'motorcycle', 'russian': 'мотоцикл', 'transcription': 'мотосайкл', 'difficulty': 2},
        {'english': 'truck', 'russian': 'грузовик', 'transcription': 'трак', 'difficulty': 2},
        {'english': 'taxi', 'russian': 'такси', 'transcription': 'тэкси', 'difficulty': 1},
        {'english': 'subway', 'russian': 'метро', 'transcription': 'сабвей', 'difficulty': 2},
        {'english': 'boat', 'russian': 'лодка', 'transcription': 'боут', 'difficulty': 1},
        {'english': 'ship', 'russian': 'корабль', 'transcription': 'шип', 'difficulty': 2},
        {'english': 'helicopter', 'russian': 'вертолет', 'transcription': 'хеликоптер', 'difficulty': 3},
        {'english': 'tram', 'russian': 'трамвай', 'transcription': 'трэм', 'difficulty': 2},
        {'english': 'scooter', 'russian': 'скутер', 'transcription': 'скутер', 'difficulty': 2},
        {'english': 'skateboard', 'russian': 'скейтборд', 'transcription': 'скейтборд', 'difficulty': 3},
        {'english': 'ambulance', 'russian': 'скорая помощь', 'transcription': 'эмбиуленс', 'difficulty': 3},
        {'english': 'fire truck', 'russian': 'пожарная машина', 'transcription': 'файер трак', 'difficulty': 3},
        {'english': 'police car', 'russian': 'полицейская машина', 'transcription': 'полис кар', 'difficulty': 3},
        {'english': 'van', 'russian': 'фургон', 'transcription': 'вэн', 'difficulty': 1},
        {'english': 'jeep', 'russian': 'джип', 'transcription': 'джип', 'difficulty': 1}
    ],
    'animals': [
        {'english': 'cat', 'russian': 'кот', 'transcription': 'кэт', 'difficulty': 1},
        {'english': 'dog', 'russian': 'собака', 'transcription': 'дог', 'difficulty': 1},
        {'english': 'bird', 'russian': 'птица', 'transcription': 'берд', 'difficulty': 1},
        {'english': 'fish', 'russian': 'рыба', 'transcription': 'фиш', 'difficulty': 1},
        {'english': 'horse', 'russian': 'лошадь', 'transcription': 'хорс', 'difficulty': 1},
        {'english': 'cow', 'russian': 'корова', 'transcription': 'кау', 'difficulty': 1},
        {'english': 'pig', 'russian': 'свинья', 'transcription': 'пиг', 'difficulty': 1},
        {'english': 'sheep', 'russian': 'овца', 'transcription': 'шип', 'difficulty': 1},
        {'english': 'lion', 'russian': 'лев', 'transcription': 'лайон', 'difficulty': 2},
        {'english': 'tiger', 'russian': 'тигр', 'transcription': 'тайгер', 'difficulty': 2},
        {'english': 'elephant', 'russian': 'слон', 'transcription': 'элефант', 'difficulty': 3},
        {'english': 'bear', 'russian': 'медведь', 'transcription': 'бэар', 'difficulty': 2},
        {'english': 'rabbit', 'russian': 'кролик', 'transcription': 'рэбит', 'difficulty': 2},
        {'english': 'mouse', 'russian': 'мышь', 'transcription': 'маус', 'difficulty': 1},
        {'english': 'butterfly', 'russian': 'бабочка', 'transcription': 'батерфлай', 'difficulty': 3},
        {'english': 'spider', 'russian': 'паук', 'transcription': 'спайдер', 'difficulty': 2},
        {'english': 'snake', 'russian': 'змея', 'transcription': 'снейк', 'difficulty': 1},
        {'english': 'frog', 'russian': 'лягушка', 'transcription': 'фрог', 'difficulty': 1},
        {'english': 'duck', 'russian': 'утка', 'transcription': 'дак', 'difficulty': 1},
        {'english': 'chicken', 'russian': 'курица', 'transcription': 'чикен', 'difficulty': 2}
    ],
    'colors': [
        {'english': 'red', 'russian': 'красный', 'transcription': 'ред', 'difficulty': 1},
        {'english': 'blue', 'russian': 'синий', 'transcription': 'блю', 'difficulty': 1},
        {'english': 'green', 'russian': 'зеленый', 'transcription': 'грин', 'difficulty': 1},
        {'english': 'yellow', 'russian': 'желтый', 'transcription': 'елоу', 'difficulty': 1},
        {'english': 'black', 'russian': 'черный', 'transcription': 'блэк', 'difficulty': 1},
        {'english': 'white', 'russian': 'белый', 'transcription': 'вайт', 'difficulty': 1},
        {'english': 'orange', 'russian': 'оранжевый', 'transcription': 'орендж', 'difficulty': 2},
        {'english': 'purple', 'russian': 'фиолетовый', 'transcription': 'перпл', 'difficulty': 2},
        {'english': 'pink', 'russian': 'розовый', 'transcription': 'пинк', 'difficulty': 1},
        {'english': 'brown', 'russian': 'коричневый', 'transcription': 'браун', 'difficulty': 2},
        {'english': 'gray', 'russian': 'серый', 'transcription': 'грэй', 'difficulty': 1},
        {'english': 'silver', 'russian': 'серебряный', 'transcription': 'силвер', 'difficulty': 2},
        {'english': 'gold', 'russian': 'золотой', 'transcription': 'голд', 'difficulty': 2},
        {'english': 'turquoise', 'russian': 'бирюзовый', 'transcription': 'теркойз', 'difficulty': 3},
        {'english': 'violet', 'russian': 'фиолетовый', 'transcription': 'вайолет', 'difficulty': 3}
    ],
    'family': [
        {'english': 'mother', 'russian': 'мать', 'transcription': 'мазер', 'difficulty': 1},
        {'english': 'father', 'russian': 'отец', 'transcription': 'фазер', 'difficulty': 1},
        {'english': 'sister', 'russian': 'сестра', 'transcription': 'систер', 'difficulty': 1},
        {'english': 'brother', 'russian': 'брат', 'transcription': 'бразер', 'difficulty': 1},
        {'english': 'grandmother', 'russian': 'бабушка', 'transcription': 'грэндмазер', 'difficulty': 2},
        {'english': 'grandfather', 'russian': 'дедушка', 'transcription': 'грэндфазер', 'difficulty': 2},
        {'english': 'aunt', 'russian': 'тетя', 'transcription': 'ант', 'difficulty': 1},
        {'english': 'uncle', 'russian': 'дядя', 'transcription': 'анкл', 'difficulty': 1},
        {'english': 'cousin', 'russian': 'двоюродный брат/сестра', 'transcription': 'казен', 'difficulty': 2},
        {'english': 'nephew', 'russian': 'племянник', 'transcription': 'нефью', 'difficulty': 2},
        {'english': 'niece', 'russian': 'племянница', 'transcription': 'нис', 'difficulty': 2},
        {'english': 'baby', 'russian': 'ребенок', 'transcription': 'бейби', 'difficulty': 1},
        {'english': 'child', 'russian': 'ребенок', 'transcription': 'чайлд', 'difficulty': 1},
        {'english': 'teenager', 'russian': 'подросток', 'transcription': 'тинэйджер', 'difficulty': 2},
        {'english': 'adult', 'russian': 'взрослый', 'transcription': 'эдалт', 'difficulty': 1}
    ],
    'school': [
        {'english': 'school', 'russian': 'школа', 'transcription': 'скул', 'difficulty': 1},
        {'english': 'teacher', 'russian': 'учитель', 'transcription': 'тичер', 'difficulty': 1},
        {'english': 'student', 'russian': 'ученик', 'transcription': 'студент', 'difficulty': 1},
        {'english': 'book', 'russian': 'книга', 'transcription': 'бук', 'difficulty': 1},
        {'english': 'pen', 'russian': 'ручка', 'transcription': 'пен', 'difficulty': 1},
        {'english': 'pencil', 'russian': 'карандаш', 'transcription': 'пенсил', 'difficulty': 1},
        {'english': 'paper', 'russian': 'бумага', 'transcription': 'пейпер', 'difficulty': 1},
        {'english': 'desk', 'russian': 'парта', 'transcription': 'деск', 'difficulty': 1},
        {'english': 'chair', 'russian': 'стул', 'transcription': 'чер', 'difficulty': 1},
        {'english': 'blackboard', 'russian': 'доска', 'transcription': 'блэкборд', 'difficulty': 2},
        {'english': 'homework', 'russian': 'домашнее задание', 'transcription': 'хоумворк', 'difficulty': 2},
        {'english': 'test', 'russian': 'тест', 'transcription': 'тест', 'difficulty': 1},
        {'english': 'exam', 'russian': 'экзамен', 'transcription': 'игзэм', 'difficulty': 2},
        {'english': 'grade', 'russian': 'оценка', 'transcription': 'грэйд', 'difficulty': 1},
        {'english': 'library', 'russian': 'библиотека', 'transcription': 'лайбрери', 'difficulty': 2}
    ]
}

# Функции
def show_home():
    st.markdown("""
    <div class="main-header">
        <h1>🚀 English Learning App</h1>
        <p>Изучайте английский язык с удовольствием!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Статистика
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{st.session_state.learned_words}</div>
            <div class="stat-label">Изучено слов</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{st.session_state.completed_quizzes}</div>
            <div class="stat-label">Пройдено тестов</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{st.session_state.streak_days}</div>
            <div class="stat-label">Дней подряд</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Кнопки действий
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📚 Изучать слова", use_container_width=True, type="primary"):
            st.session_state.page = "words"
            st.rerun()
    
    with col2:
        if st.button("🧠 Пройти тест", use_container_width=True, type="primary"):
            st.session_state.page = "quiz"
            st.rerun()
    
    with col3:
        if st.button("📊 Мой прогресс", use_container_width=True, type="primary"):
            st.session_state.page = "progress"
            st.rerun()

def show_words():
    st.markdown("""
    <div class="main-header">
        <h1>📚 Словарь</h1>
        <p>Изучайте слова по категориям</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Кнопка назад
    if st.button("← Назад", type="secondary"):
        st.session_state.page = "home"
        st.rerun()
    
    # Выбор категории
    category = st.selectbox(
        "Выберите категорию:",
        ["house", "food", "clothes", "transport", "animals", "colors", "family", "school"],
        format_func=lambda x: {
            "house": "🏠 Дом",
            "food": "🍎 Еда", 
            "clothes": "👕 Одежда",
            "transport": "🚗 Транспорт",
            "animals": "🐾 Животные",
            "colors": "🎨 Цвета",
            "family": "👨‍👩‍👧‍👦 Семья",
            "school": "📚 Школа"
        }[x]
    )
    
    # Статистика категории
    words = words_data[category]
    learned_in_category = sum(1 for word in words if word['english'] in st.session_state.learned_words_list)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Всего слов", len(words))
    with col2:
        st.metric("Изучено", f"{learned_in_category}/{len(words)}")
    
    # Прогресс-бар
    progress = learned_in_category / len(words)
    st.progress(progress)
    
    st.markdown("---")
    
    # Показ слов
    for word in words:
        is_learned = word['english'] in st.session_state.learned_words_list
        
        # Стиль карточки в зависимости от статуса изучения
        if is_learned:
            card_style = """
            <div class="word-card" style="border-left: 4px solid #10B981; background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);">
                <div class="english-word" style="color: #059669;">{english} ✅</div>
                <div class="russian-word">{russian} <span style="color: #666; font-size: 0.9em;">({english})</span></div>
                <div class="transcription">[{transcription}]</div>
            </div>
            """
        else:
            card_style = """
            <div class="word-card">
                <div class="english-word">{english}</div>
                <div class="russian-word">{russian} <span style="color: #666; font-size: 0.9em;">({english})</span></div>
                <div class="transcription">[{transcription}]</div>
            </div>
            """
        
        st.markdown(card_style.format(
            english=word['english'],
            russian=word['russian'],
            transcription=word['transcription']
        ), unsafe_allow_html=True)
        
        # Кнопки действий
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            if not is_learned:
                if st.button(f"✅ Изучить", key=f"learn_{word['english']}", type="primary"):
                    # Добавляем слово в изученные
                    st.session_state.learned_words_list.append(word['english'])
                    st.session_state.learned_words += 1
                    # Логируем прогресс по датам
                    today_str = datetime.now().strftime('%Y-%m-%d')
                    if 'user_progress' not in st.session_state or not isinstance(st.session_state.user_progress, dict):
                        st.session_state.user_progress = {}
                    st.session_state.user_progress[today_str] = st.session_state.user_progress.get(today_str, 0) + 1
                    
                    # Проверяем достижения
                    check_achievements()
                    
                    st.success(f"🎉 Отлично! Вы изучили слово '{word['english']}'")
                    st.rerun()
            else:
                st.success("✅ Изучено!")
        
        with col2:
            if st.button(f"🔄 Повторить", key=f"repeat_{word['english']}"):
                # Увеличиваем счетчик попыток
                if word['english'] not in st.session_state.word_attempts:
                    st.session_state.word_attempts[word['english']] = 0
                st.session_state.word_attempts[word['english']] += 1
                
                st.info(f"🔄 Повторение #{st.session_state.word_attempts[word['english']]} слова '{word['english']}'")
        
        with col3:
            # Показываем количество попыток
            attempts = st.session_state.word_attempts.get(word['english'], 0)
            if attempts > 0:
                st.caption(f"Повторений: {attempts}")
        
        st.markdown("---")
    
    # Кнопка "Изучить все слова в категории"
    if learned_in_category < len(words):
        if st.button(f"🚀 Изучить все слова в категории", type="primary", use_container_width=True):
            # Добавляем все не изученные слова
            new_words = [word['english'] for word in words if word['english'] not in st.session_state.learned_words_list]
            st.session_state.learned_words_list.extend(new_words)
            st.session_state.learned_words += len(new_words)
            # Логируем прогресс за сегодня суммарно
            if new_words:
                today_str = datetime.now().strftime('%Y-%m-%d')
                if 'user_progress' not in st.session_state or not isinstance(st.session_state.user_progress, dict):
                    st.session_state.user_progress = {}
                st.session_state.user_progress[today_str] = st.session_state.user_progress.get(today_str, 0) + len(new_words)
            
            # Проверяем достижения
            check_achievements()
            
            st.success(f"🎉 Поздравляем! Вы изучили все слова в категории '{category}'!")
            st.rerun()
    else:
        st.success("🏆 Поздравляем! Вы изучили все слова в этой категории!")

def check_achievements():
    """Проверяем и обновляем достижения"""
    learned_count = len(st.session_state.learned_words_list)
    
    # Обновляем достижения на основе изученных слов
    if learned_count >= 10 and st.session_state.streak_days == 0:
        st.session_state.streak_days = 1
    elif learned_count >= 50:
        st.session_state.streak_days = 7
    elif learned_count >= 100:
        st.session_state.streak_days = 30

def show_quiz():
    st.markdown("""
    <div class="main-header">
        <h1>🧠 Тесты</h1>
        <p>Проверьте свои знания</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Кнопка назад
    if st.button("← Назад", type="secondary"):
        st.session_state.page = "home"
        st.rerun()
    
    # Выбор типа теста
    quiz_type = st.selectbox(
        "Выберите тип теста:",
        ["multiple_choice", "translation"],
        format_func=lambda x: {
            "multiple_choice": "🎯 Выбери перевод",
            "translation": "✍️ Напиши слово"
        }[x]
    )
    
    if st.button("🚀 Начать тест", type="primary", use_container_width=True):
        # Полный сброс состояния теста
        st.session_state.current_quiz = None
        st.session_state.quiz_questions = []
        st.session_state.current_question = 0
        st.session_state.quiz_score = 0
        
        # Принудительная очистка кэша
        import time
        time.sleep(0.1)
        
        # Устанавливаем тип теста
        st.session_state.current_quiz = quiz_type
        
        # Генерируем новые вопросы
        if quiz_type == "multiple_choice":
            generate_multiple_choice_quiz()
        elif quiz_type == "translation":
            generate_translation_quiz()
        
        # Принудительное обновление
        st.rerun()
    
    # Показ теста
    if st.session_state.current_quiz:
        show_current_quiz()

def generate_multiple_choice_quiz():
    questions = []
    all_words = []
    for category_words in words_data.values():
        all_words.extend(category_words)
    
    # Принудительно очищаем предыдущие вопросы
    questions = []
    
    for _ in range(5):  # 5 вопросов
        correct_word = random.choice(all_words)
        wrong_words = random.sample([w for w in all_words if w != correct_word], 3)
        
        # Варианты ответов на русском
        options = [correct_word['russian']] + [w['russian'] for w in wrong_words]
        random.shuffle(options)
        
        # Принудительно создаем новый вопрос с английским словом
        new_question = {
            'english': str(correct_word['english']),  # Принудительно строка
            'options': options,
            'correct': correct_word['russian']
        }
        questions.append(new_question)
    
    # Принудительно обновляем состояние
    st.session_state.quiz_questions = questions
    st.session_state.quiz_questions = questions.copy()  # Дублируем для надежности

def generate_translation_quiz():
    questions = []
    all_words = []
    for category_words in words_data.values():
        all_words.extend(category_words)
    
    # Принудительно очищаем предыдущие вопросы
    questions = []
    
    for _ in range(5):  # 5 вопросов
        word = random.choice(all_words)
        
        # Принудительно создаем новый вопрос с английским словом
        new_question = {
            'english': str(word['english']),  # Принудительно строка
            'russian': word['russian'],
            'transcription': word['transcription']
        }
        questions.append(new_question)
    
    # Принудительно обновляем состояние
    st.session_state.quiz_questions = questions
    st.session_state.quiz_questions = questions.copy()  # Дублируем для надежности


def show_current_quiz():
    # Проверяем, что вопросы есть
    if not st.session_state.quiz_questions or len(st.session_state.quiz_questions) == 0:
        st.info("Нажмите 'Начать тест' для начала тестирования")
        return
    
    if st.session_state.current_question >= len(st.session_state.quiz_questions):
        # Тест завершен
        show_quiz_results()
        return
    
    question = st.session_state.quiz_questions[st.session_state.current_question]
    
    st.markdown(f"""
    <div class="quiz-question">
        <h2>Вопрос {st.session_state.current_question + 1} из {len(st.session_state.quiz_questions)}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.current_quiz == "multiple_choice":
        st.markdown(f"**Как переводится слово «{question['english']}»?**")
        
        selected = st.radio("Выберите ответ:", question['options'], key=f"q_{st.session_state.current_question}")
        
        if st.button("Ответить", type="primary"):
            if selected == question['correct']:
                st.session_state.quiz_score += 1
                st.success("✅ Правильно!")
            else:
                st.error(f"❌ Неправильно! Правильный ответ: {question['correct']}")
            
            st.session_state.current_question += 1
            time.sleep(1)
            st.rerun()
    
    elif st.session_state.current_quiz == "translation":
        st.markdown(f"**Напишите русский перевод для «{question['english']}»**")
        st.markdown(f"*Транскрипция: [{question['transcription']}]*")
        
        answer = st.text_input("Ваш ответ:", key=f"q_{st.session_state.current_question}")
        
        if st.button("Ответить", type="primary"):
            if answer.lower().strip() == question['russian'].lower():
                st.session_state.quiz_score += 1
                st.success("✅ Правильно!")
            else:
                st.error(f"❌ Неправильно! Правильный ответ: {question['russian']}")
            
            st.session_state.current_question += 1
            time.sleep(1)
            st.rerun()
    

def show_quiz_results():
    score = st.session_state.quiz_score
    total = len(st.session_state.quiz_questions) if st.session_state.quiz_questions else 1
    percentage = (score / total) * 100 if total > 0 else 0
    
    st.markdown(f"""
    <div class="quiz-question">
        <h2>🎉 Тест завершен!</h2>
        <h3>Результат: {score} из {total} ({percentage:.0f}%)</h3>
    </div>
    """, unsafe_allow_html=True)
    
    if percentage >= 80:
        st.success("🏆 Отличный результат! Вы хорошо знаете английский!")
    elif percentage >= 60:
        st.info("👍 Хороший результат! Продолжайте изучать!")
    else:
        st.warning("📚 Нужно больше практики! Изучайте слова и пробуйте снова!")
    
    st.session_state.completed_quizzes += 1
    
    if st.button("🔄 Пройти еще один тест", type="primary"):
        st.session_state.current_quiz = None
        st.rerun()
    
    if st.button("🏠 На главную", type="secondary"):
        st.session_state.page = "home"
        st.rerun()

def show_progress():
    st.markdown("""
    <div class="main-header">
        <h1>📊 Мой прогресс</h1>
        <p>Отслеживайте свои достижения</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Кнопка назад
    if st.button("← Назад", type="secondary"):
        st.session_state.page = "home"
        st.rerun()
    
    # Достижения
    st.markdown("## 🏆 Достижения")
    
    achievements = [
        {"emoji": "🎯", "name": "Первые шаги", "desc": "Изучите первые 10 слов", "unlocked": st.session_state.learned_words >= 10},
        {"emoji": "📚", "name": "Словарный запас", "desc": "Изучите 50 слов", "unlocked": st.session_state.learned_words >= 50},
        {"emoji": "🧠", "name": "Тест-мастер", "desc": "Пройдите 5 тестов", "unlocked": st.session_state.completed_quizzes >= 5},
        {"emoji": "🏆", "name": "Эксперт", "desc": "Изучите 100 слов", "unlocked": st.session_state.learned_words >= 100},
        {"emoji": "⚡", "name": "Быстрый ученик", "desc": "Пройдите тест на 100%", "unlocked": st.session_state.quiz_score >= 5},
        {"emoji": "📅", "name": "Постоянство", "desc": "Занимайтесь 7 дней подряд", "unlocked": st.session_state.streak_days >= 7},
        {"emoji": "🎨", "name": "Категорийный эксперт", "desc": "Изучите все слова в одной категории", "unlocked": any(sum(1 for word in words if word['english'] in st.session_state.learned_words_list) == len(words) for words in words_data.values())},
        {"emoji": "🔄", "name": "Упорный ученик", "desc": "Повторите слово 5 раз", "unlocked": any(attempts >= 5 for attempts in st.session_state.word_attempts.values())}
    ]
    
    for achievement in achievements:
        if achievement["unlocked"]:
            st.markdown(f"""
            <div class="achievement-card">
                <div class="achievement-emoji">{achievement['emoji']}</div>
                <div class="achievement-name">{achievement['name']}</div>
                <div class="achievement-desc">{achievement['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="background: #f0f0f0; padding: 1.5rem; border-radius: 10px; margin: 1rem 0; text-align: center; opacity: 0.6;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">🔒</div>
                <div style="font-size: 1.5rem; font-weight: bold; margin: 0; color: #666;">{achievement['name']}</div>
                <div style="font-size: 1rem; margin: 0.5rem 0 0 0; color: #666;">{achievement['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # График прогресса
    st.markdown("## 📈 График изучения")
    
    # Создаем данные за последние 30 дней на основе фактических событий
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=29)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    daily_counts = []
    user_progress = st.session_state.get('user_progress', {}) if isinstance(st.session_state.get('user_progress', {}), dict) else {}
    for d in dates:
        key = d.strftime('%Y-%m-%d')
        daily_counts.append(int(user_progress.get(key, 0)))
    cumulative = pd.Series(daily_counts).cumsum()
    # Если данных нет, показываем плоскую линию с текущим числом изученных слов
    if cumulative.iloc[-1] < st.session_state.learned_words:
        delta = st.session_state.learned_words - int(cumulative.iloc[-1])
        cumulative.iloc[-1] += delta
    df = pd.DataFrame({
        'Дата': dates,
        'Изучено слов': cumulative
    })
    
    fig = px.line(df, x='Дата', y='Изучено слов', 
                  title='Прогресс изучения слов',
                  color_discrete_sequence=['#667eea'])
    
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=12)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Статистика по категориям
    st.markdown("## 📊 Статистика по категориям")
    
    category_stats = []
    for category, words in words_data.items():
        learned_in_category = sum(1 for word in words if word['english'] in st.session_state.learned_words_list)
        category_stats.append({
            'Категория': {
                'house': '🏠 Дом',
                'food': '🍎 Еда',
                'clothes': '👕 Одежда',
                'transport': '🚗 Транспорт',
                'animals': '🐾 Животные',
                'colors': '🎨 Цвета',
                'family': '👨‍👩‍👧‍👦 Семья',
                'school': '📚 Школа'
            }[category],
            'Всего слов': len(words),
            'Изучено': learned_in_category,
            'Прогресс': f"{(learned_in_category / len(words) * 100):.0f}%"
        })
    
    df_stats = pd.DataFrame(category_stats)
    st.dataframe(df_stats, use_container_width=True)
    
    # Список изученных слов
    if st.session_state.learned_words_list:
        st.markdown("## 📝 Изученные слова")
        
        # Группируем слова по категориям
        learned_by_category = {}
        for category, words in words_data.items():
            learned_in_category = [word['english'] for word in words if word['english'] in st.session_state.learned_words_list]
            if learned_in_category:
                learned_by_category[category] = learned_in_category
        
        for category, words in learned_by_category.items():
            category_name = {
                'house': '🏠 Дом',
                'food': '🍎 Еда',
                'clothes': '👕 Одежда',
                'transport': '🚗 Транспорт',
                'animals': '🐾 Животные',
                'colors': '🎨 Цвета',
                'family': '👨‍👩‍👧‍👦 Семья',
                'school': '📚 Школа'
            }[category]
            
            st.markdown(f"### {category_name}")
            
            # Показываем слова в виде тегов
            word_tags = []
            for word in words:
                attempts = st.session_state.word_attempts.get(word, 0)
                if attempts > 0:
                    word_tags.append(f"**{word}** (повторений: {attempts})")
                else:
                    word_tags.append(f"**{word}**")
            
            st.markdown(", ".join(word_tags))
            st.markdown("---")
    
    # Топ повторяемых слов
    if st.session_state.word_attempts:
        st.markdown("## 🔄 Топ повторяемых слов")
        
        sorted_attempts = sorted(st.session_state.word_attempts.items(), key=lambda x: x[1], reverse=True)
        
        for word, attempts in sorted_attempts[:5]:  # Топ 5
            st.markdown(f"**{word}**: {attempts} повторений")
    
    # Общая статистика
    st.markdown("## 📈 Общая статистика")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Всего изучено слов", len(st.session_state.learned_words_list))
    
    with col2:
        total_attempts = sum(st.session_state.word_attempts.values())
        st.metric("Всего повторений", total_attempts)
    
    with col3:
        if st.session_state.learned_words_list:
            avg_attempts = total_attempts / len(st.session_state.learned_words_list)
            st.metric("Среднее повторений", f"{avg_attempts:.1f}")
        else:
            st.metric("Среднее повторений", "0")
    
    with col4:
        completed_categories = sum(1 for words in words_data.values() 
                                 if all(word['english'] in st.session_state.learned_words_list for word in words))
        st.metric("Завершенных категорий", f"{completed_categories}/{len(words_data)}")

# Основная логика
if 'page' not in st.session_state:
    st.session_state.page = "home"

# Отображение страниц
if st.session_state.page == "home":
    show_home()
elif st.session_state.page == "words":
    show_words()
elif st.session_state.page == "quiz":
    show_quiz()
elif st.session_state.page == "progress":
    show_progress()

# Боковая панель
with st.sidebar:
    st.markdown("## 🎯 Быстрая навигация")
    
    if st.button("🏠 Главная", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()
    
    if st.button("📚 Словарь", use_container_width=True):
        st.session_state.page = "words"
        st.rerun()
    
    if st.button("🧠 Тесты", use_container_width=True):
        st.session_state.page = "quiz"
        st.rerun()
    
    if st.button("📊 Прогресс", use_container_width=True):
        st.session_state.page = "progress"
        st.rerun()
    
    st.markdown("---")
    
    st.markdown("## 📱 Мобильная версия")
    st.info("Это приложение оптимизировано для мобильных устройств! Откройте его в браузере телефона.")
    
    st.markdown("## 💾 Экспорт/Импорт прогресса")
    export_data = {
        'learned_words': st.session_state.get('learned_words', 0),
        'completed_quizzes': st.session_state.get('completed_quizzes', 0),
        'streak_days': st.session_state.get('streak_days', 0),
        'quiz_score': st.session_state.get('quiz_score', 0),
        'learned_words_list': st.session_state.get('learned_words_list', []),
        'word_attempts': st.session_state.get('word_attempts', {}),
        'user_progress': st.session_state.get('user_progress', {})
    }
    st.download_button(
        label="⬇️ Экспортировать прогресс (JSON)",
        data=json.dumps(export_data, ensure_ascii=False, indent=2),
        file_name="progress.json",
        mime="application/json",
        use_container_width=True
    )
    uploaded = st.file_uploader("Загрузите файл прогресса (JSON)", type=["json"])
    if uploaded is not None:
        try:
            imported = json.load(uploaded)
            st.session_state.learned_words = int(imported.get('learned_words', 0))
            st.session_state.completed_quizzes = int(imported.get('completed_quizzes', 0))
            st.session_state.streak_days = int(imported.get('streak_days', 0))
            st.session_state.quiz_score = int(imported.get('quiz_score', 0))
            st.session_state.current_quiz = None
            st.session_state.learned_words_list = list(imported.get('learned_words_list', []))
            st.session_state.word_attempts = dict(imported.get('word_attempts', {}))
            st.session_state.user_progress = dict(imported.get('user_progress', {}))
            st.success("✅ Прогресс импортирован! Перезагружаем...")
            st.rerun()
        except Exception as e:
            st.error(f"Не удалось импортировать: {e}")

    st.markdown("## 🔄 Сброс прогресса")
    confirm_reset = st.checkbox("Я понимаю, что данные будут удалены без возможности восстановления")
    if st.button("🗑️ Подтвердить сброс", type="secondary", disabled=not confirm_reset):
        st.session_state.learned_words = 0
        st.session_state.completed_quizzes = 0
        st.session_state.streak_days = 0
        st.session_state.quiz_score = 0
        st.session_state.current_quiz = None
        st.session_state.learned_words_list = []
        st.session_state.word_attempts = {}
        st.session_state.user_progress = {}
        st.success("Прогресс сброшен!")
        st.rerun()
