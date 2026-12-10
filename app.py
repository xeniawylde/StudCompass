import streamlit as st
import calendar
import random
from datetime import datetime, date
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database import get_all_subjects, get_all_questions_by_subject

st.set_page_config(page_title="СтудКомпас", page_icon="🧭", layout="wide")

# css главный экран
st.markdown("""
<style>
    html, body, [class*="css"] {
        font-family: 'Segoe UI', 'Roboto', sans-serif;
    }
    
    /* синяя плашка приветствия */
    .custom-card {
        background: #1F2937; /*синий */
        border-radius: 20px;
        padding: 30px;
        color: white;
        box-shadow: 0 10px 20px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .custom-card h2 { margin: 0; font-size: 28px; font-weight: 600; }
    .custom-card p { margin-top: 10px; font-size: 16px; opacity: 0.9; }
    
    /*белые карточки */
    .stat-card {
        background-color: #FFFFFF;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.03);
        border: none;
        text-align: center;
    }
    .stat-card h3 { color: #1F2937; margin: 0; font-size: 32px; }
    .stat-card p { color: #888; margin: 5px 0 0 0; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; }
    
    /*прсиковая плашка для дней */
    .days-card {
        background-color: #E59866; /*персиковый */
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 10px rgba(229, 152, 102, 0.4);
    }
    .days-card h1 { margin: 0; font-size: 50px; font-weight: 800; }
    .days-card p { margin: 5px 0 0 0; font-size: 15px; font-weight: 500; }

    /*диаграмма кругом */
    .donut-chart {
        width: 150px;
        height: 150px;
        border-radius: 50%;
        background: conic-gradient(#E59866 calc(var(--percent) * 1%), #1F2937 0); /* персиковый и синий */
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 0 auto 15px auto;
    }
    .donut-inner {
        width: 110px;
        height: 110px;
        border-radius: 50%;
        background-color: white;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }
    .donut-inner h2 { margin: 0; color: #1F2937; font-size: 28px; }
    .donut-inner p { margin: 0; color: #888; font-size: 12px; }
</style>
""", unsafe_allow_html=True)

# приветсвтие 
st.markdown("""
<div class="custom-card">
    <h2>Привет, Студент! 👋</h2>
    <p>Добро пожаловать в СтудКомпас. Здесь ты сможешь следить за расписанием, отслеживать прогресс в учебе и повторять вопросы по карточкам.</p>
    <p>Разработано для студентов СПБ КЭиИТ.</p>
</div>
""", unsafe_allow_html=True)

# статистика и график
subjects = get_all_subjects()
total_subj = len(subjects)
total_q = 0
known_q = 0
for s in subjects:
    questions = get_all_questions_by_subject(s[0])
    total_q += len(questions)
    known_q += sum(1 for q in questions if q[3] == 'Знаю')
percent = int((known_q / total_q * 100)) if total_q > 0 else 0

# 3 колонки 2 для статистики 1 для диаграммы
col_stat, col_chart = st.columns([2, 1])

with col_stat:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="stat-card"><h3>{total_subj}</h3><p>Предметов</p></div>', unsafe_allow_html=True)
        st.write("") # Отступ
        st.markdown(f'<div class="stat-card"><h3>{total_q}</h3><p>Всего вопросов</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="stat-card"><h3>{known_q}</h3><p>Выучено</p></div>', unsafe_allow_html=True)
        st.write("") 
        st.markdown(f'<div class="stat-card"><h3>{total_q - known_q}</h3><p>Осталось</p></div>', unsafe_allow_html=True)

with col_chart:
    # диаграмма прогресса
    st.markdown(f"""
    <div class="stat-card" style="height: 100%; display: flex; flex-direction: column; justify-content: center;">
        <div class="donut-chart" style="--percent: {percent};">
            <div class="donut-inner">
                <h2>{percent}%</h2>
                <p>Готовность</p>
            </div>
        </div>
        <p style="margin:0; color:#888; font-size:12px;">Общий прогресс</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

#прогресс по предметам и календарь
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("📚 Твои предметы")
    if not subjects:
        st.info("У тебя пока нет предметов. Перейди во вкладку 'Сессия', чтобы начать!")
    else:
        for subj in subjects:
            questions = get_all_questions_by_subject(subj[0])
            total = len(questions)
            if total > 0:
                known = sum(1 for q in questions if q[3] == 'Знаю')
                with st.container(border=True):
                    st.write(f"**{subj[1]}**")
                    st.progress(known / total)
                    st.caption(f"Выучено {known} из {total}")
            else:
                st.write(f"📁 **{subj[1]}** — пока нет вопросов")

with col_right:
    st.subheader("📅 Календарь")
    
    now = datetime.now()
    year, month, today = now.year, now.month, now.day
    cal = calendar.monthcalendar(year, month)
    months_ru = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
    
    #сборка календ html
    html = f'''
    <div style="background-color: #1F2937; border-radius: 15px; padding: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); text-align: center; font-family: 'Segoe UI', sans-serif; margin-bottom: 20px; color: white;">
        <h3 style="margin-top: 0; color: white; font-size: 20px;">{months_ru[month-1]} {year}</h3>
        <div style="display: grid; grid-template-columns: repeat(7, 1fr); gap: 5px; margin-top: 15px;">
            <div style="font-weight: bold; color: #888; font-size: 12px;">Пн</div>
            <div style="font-weight: bold; color: #888; font-size: 12px;">Вт</div>
            <div style="font-weight: bold; color: #888; font-size: 12px;">Ср</div>
            <div style="font-weight: bold; color: #888; font-size: 12px;">Чт</div>
            <div style="font-weight: bold; color: #888; font-size: 12px;">Пт</div>
            <div style="font-weight: bold; color: #888; font-size: 12px;">Сб</div>
            <div style="font-weight: bold; color: #888; font-size: 12px;">Вс</div>
    '''
    
    for week in cal:
        for day in week:
            if day == 0:
                html += '<div style="padding: 8px;"></div>'
            else:
                if day == today:
                    #сгодняшний день персиковым кружком
                    html += f'<div style="padding: 8px; background-color: #E59866; color: white; font-weight: bold; border-radius: 50%; width: 30px; height: 30px; display: flex; align-items: center; justify-content: center; margin: 0 auto;">{day}</div>'
                else:
                    #обычные дни
                    html += f'<div style="padding: 8px; color: white; width: 30px; height: 30px; display: flex; align-items: center; justify-content: center; margin: 0 auto;">{day}</div>'
                    
    html += "</div></div>"
    
    # готовый html
    st.markdown(html, unsafe_allow_html=True)
    
    #обратный отсчет
    session_date = datetime(2027, 1, 15)
    days_left = (session_date - now).days
    
    if days_left > 0:
        st.markdown(f'''
        <div style="background-color: #E59866; color: white; padding: 20px; border-radius: 15px; text-align: center; box-shadow: 0 4px 10px rgba(229, 152, 102, 0.4);">
            <h1 style="margin: 0; font-size: 50px; font-weight: 800;">{days_left}</h1>
            <p style="margin: 5px 0 0 0; font-size: 15px; font-weight: 500;">дней до сессии</p>
        </div>
        ''', unsafe_allow_html=True)

#советы на день
st.divider()
advices = ["💡 Не пытайся выучить всё за один день. Делай перерывы!", "💡 Используй режим 'Карточки' для активного повторения.", "💡 Учи сложные темы в первой половине дня.", "💡 Метод Помодоро (25/5) помогает не перегореть."]
st.info(random.choice(advices))