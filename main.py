import streamlit as st

# Настройка страницы
st.set_page_config(page_title="СтудКомпас", page_icon="🧭", layout="wide")

# --- КРАСИВЫЙ CSS ДЛЯ БОКОВОЙ ПАНЕЛИ ---
st.markdown("""
<style>
    /* Стили для боковой панели */
    [data-testid="stSidebar"] {
        background:  #F4E8D3 100%; 
        border-right: none;
    }
    
    /* Цвет текста в боковой панели */
    [data-testid="stSidebar"] * {
        color: #973714 !important;
    }
    
    /* Красивое название проекта вверху сайдбара */
    .sidebar-title {
        font-size: 24px;
        font-weight: 800;
        text-align: center;
        margin-bottom: 30px;
        color: #973714 !important; /* Оранжевый акцент */
        text-shadow: 0px 2px 4px rgba(0,0,0,0.3);
    }
    
    /* Стили для кнопок навигации (чтобы при наведении подсвечивались) */
    [data-testid="stSidebarNav"] a {
        border-radius: 10px;
        margin-bottom: 5px;
        transition: background-color 0.3s;
    }
    [data-testid="stSidebarNav"] a:hover {
        background-color: rgba(255, 127, 80, 0.2); /* Оранжевый фон при наведении */
    }
    
    /* Скрываем стандартную навигацию (если она не нужна, но Streamlit ее рисует) */
    [data-testid="stSidebarNav"]::before {
        content: "Меню";
        display: block;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 1px;
        opacity: 0.5;
        margin-bottom: 10px;
        padding-left: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- ДОБАВЛЯЕМ ЗАГОЛОВОК В САЙДБАР ---
# Используем st.sidebar для вывода контента слева
st.sidebar.markdown('<div class="sidebar-title">🧭 СтудКомпас</div>', unsafe_allow_html=True)


# --- НАВИГАЦИЯ ---
page_home = st.Page("app.py", title="Главная", icon="🏠", default=True)
page_schedule = st.Page("pages/1_Расписание.py", title="Расписание", icon="📅")
page_session = st.Page("pages/2_Сессия.py", title="Сессия", icon="📚")
page_timer = st.Page("pages/3_Таймер.py", title="Таймер", icon="🍅")

pg = st.navigation([page_home, page_schedule, page_session, page_timer])

# --- ФУТЕР (внизу сайдбара) ---
st.sidebar.markdown("---")
st.sidebar.info("💡 Проект для конкурса. Выполнила студентка группы 11ОП.")

# Запускаем выбранную страницу
pg.run()