import streamlit as st
import time

st.set_page_config(page_title="Таймер Помодоро", page_icon="🍅", layout="centered")

# --- КРАСИВЫЙ CSS ДЛЯ КРУГОВОГО ТАЙМЕРА ---
st.markdown("""
<style>
    /* Контейнер для центрирования */
    .timer-wrapper {
        display: flex;
        justify-content: center;
        margin-top: 20px;
        margin-bottom: 20px;
    }
    
    /* Сам круг */
    .timer-circle {
        width: 280px;
        height: 280px;
        border-radius: 50%;
        background: conic-gradient(#FF7F50 calc(var(--percent) * 1%), #E0E0E0 0);
        display: flex;
        justify-content: center;
        align-items: center;
        position: relative;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        transition: background 1s linear;
    }
    
    /* Внутренний белый круг */
    .timer-inner {
        width: 250px;
        height: 250px;
        border-radius: 50%;
        background-color: white;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        box-shadow: inset 0 0 15px rgba(0,0,0,0.05);
    }
    
    /* Цифры времени */
    .timer-text {
        font-size: 60px;
        font-weight: 800;
        color: #2C3E50;
        font-family: 'Segoe UI', sans-serif;
        margin: 0;
        line-height: 1;
    }
    
    /* Подпись режима (Работа/Отдых) */
    .timer-label {
        font-size: 16px;
        color: #999;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 10px;
        font-weight: 600;
    }
    
    /* Стили для счетчика помидорок */
    .pomodoro-count {
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        color: #FF7F50;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🍅 Таймер Помодоро")
st.write("Сфокусируйся на 25 минут, затем отдохни 5 минут.")

# Инициализация памяти
if 'time_left' not in st.session_state:
    st.session_state.time_left = 25 * 60
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_type' not in st.session_state:
    st.session_state.timer_type = "Работа"
if 'pomodoro_count' not in st.session_state:
    st.session_state.pomodoro_count = 0 # Счетчик завершенных циклов!

# Функция форматирования времени
def format_time(seconds):
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins:02d}:{secs:02d}"

timer_placeholder = st.empty()

# Функция отрисовки круга
def draw_timer(seconds_left, total_seconds, label):
    # Вычисляем процент для закрашивания круга (сколько прошло)
    percent = int((1 - seconds_left / total_seconds) * 100)
    time_str = format_time(seconds_left)
    
    html = f"""
    <div class="timer-wrapper">
        <div class="timer-circle" style="--percent: {percent};">
            <div class="timer-inner">
                <p class="timer-text">{time_str}</p>
                <p class="timer-label">{label}</p>
            </div>
        </div>
    </div>
    """
    timer_placeholder.markdown(html, unsafe_allow_html=True)

# --- УПРАВЛЕНИЕ ---
col1, col2, col3 = st.columns(3)

with col1:
    if not st.session_state.timer_running:
        if st.button("▶️ Старт", use_container_width=True):
            st.session_state.timer_running = True
            st.rerun()
    else:
        if st.button("⏸️ Пауза", use_container_width=True):
            st.session_state.timer_running = False
            st.rerun()

with col2:
    if st.button("🔄 Сброс", use_container_width=True):
        st.session_state.timer_running = False
        st.session_state.time_left = 25 * 60 if st.session_state.timer_type == "Работа" else 5 * 60
        st.rerun()

with col3:
    if st.button("☕ Перерыв 5 мин", use_container_width=True):
        st.session_state.timer_running = False
        st.session_state.timer_type = "Отдых"
        st.session_state.time_left = 5 * 60
        st.rerun()

# --- ЛОГИКА РАБОТЫ ---
total_time = 25 * 60 if st.session_state.timer_type == "Работа" else 5 * 60

if st.session_state.timer_running:
    while st.session_state.time_left > 0:
        draw_timer(st.session_state.time_left, total_time, st.session_state.timer_type)
        time.sleep(1)
        st.session_state.time_left -= 1
        
    # Когда время вышло
    st.session_state.timer_running = False
    draw_timer(0, total_time, "Время вышло!")
    st.balloons()
    
    # Если это была работа - увеличиваем счетчик
    if st.session_state.timer_type == "Работа":
        st.session_state.pomodoro_count += 1
        
    st.success("Пора сделать перерыв или начать новую задачу!")
else:
    draw_timer(st.session_state.time_left, total_time, st.session_state.timer_type)

# --- ВЫВОД СЧЕТЧИКА ---
st.markdown(f'<div class="pomodoro-count">🍅 Завершено помидорок: {st.session_state.pomodoro_count}</div>', unsafe_allow_html=True)