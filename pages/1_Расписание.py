import streamlit as st
import pandas as pd
import sys
import os
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

st.set_page_config(page_title="Расписание", page_icon="📅", layout="wide")

# --- КРАСИВЫЙ CSS ДЛЯ РАСПИСАНИЯ ---
st.markdown("""
<style>
        /* Стили для текстовых полей (ввода) */
    div[data-baseweb="input"] {
        background-color: #E3F2FD !important; 
        border-radius: 8px !important;
        border: 1px solid #90CAF9 !important;
    }
    
    /* Текст внутри поля */
    div[data-baseweb="input"] input {
        color: #1F2937 !important; /* Темный текст для читаемости */
    }
    
    /* Стили для блока загрузки файла (Upload) */
    section[data-testid="stFileUploaderDropzone"] {
        background-color: #E3F2FD !important; /* Светло-голубой фон */
        border: 1px dashed #64B5F6 !important;
        border-radius: 8px !important;
    }
    
    /* Текст внутри загрузчика */
    section[data-testid="stFileUploaderDropzone"] * {
        color: #1F2937 !important;
    }


    .lesson-card {
        background-color: white;
        border-radius: 15px;
        padding: 15px 20px;
        margin-bottom: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #FF7F50; /* Оранжевая полоска слева */
        display: flex;
        align-items: center;
        transition: transform 0.2s;
    }
    .lesson-card:hover {
        transform: translateX(5px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.1);
    }
    .lesson-time {
        font-size: 18px;
        font-weight: 700;
        color: #2C3E50;
        width: 80px;
    }
    .lesson-info {
        flex-grow: 1;
        padding-left: 15px;
    }
    .lesson-subject {
        font-size: 18px;
        font-weight: 600;
        color: #333;
        margin: 0;
    }
    .lesson-teacher {
        font-size: 14px;
        color: #777;
        margin: 5px 0 0 0;
    }
    .lesson-room {
        background-color: #FFF0E6;
        color: #FF7F50;
        padding: 5px 10px;
        border-radius: 8px;
        font-weight: bold;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

st.title("📅 Расписание группы 11 ОП")
st.write("Загрузите файл Excel (.xlsx), и он автоматически превратится в красивое расписание.")

uploaded_file = st.file_uploader("Выберите файл", type=["xlsx", "xls"], label_visibility="collapsed")

if uploaded_file is not None:
    try:
        df = pd.read_excel(uploaded_file, header=None)
        df = df.dropna(how='all').dropna(axis=1, how='all')
        
        if str(df.iloc[0, 0]).strip() == 'День':
            df = df.iloc[1:].reset_index(drop=True)
            
        st.success("Файл успешно загружен и распознан!")
        
        days = df[0].dropna().unique()
        
        if len(days) > 0:
            # Создаем вкладки для дней
            tabs = st.tabs([str(d) for d in days])
            
            for i, day in enumerate(days):
                with tabs[i]:
                    day_df = df[df[0] == day]
                    
                    for index, row in day_df.iterrows():
                        time_slot = row[1]
                        subject = row[2]
                        teacher = row[3]
                        room = row[4] if len(row) > 4 and pd.notna(row[4]) else "-"
                        
                        # Выбираем эмодзи для предмета (по первым буквам)
                        subject_lower = str(subject).lower()
                        if "мат" in subject_lower: icon = "📐"
                        elif "информ" in subject_lower or "программ" in subject_lower: icon = "💻"
                        elif "истор" in subject_lower: icon = "📜"
                        elif "физ" in subject_lower: icon = "🏃"
                        elif "ин.яз" in subject_lower or "язык" in subject_lower: icon = "🇬🇧"
                        elif "архитект" in subject_lower: icon = "🖥️"
                        elif "операцион" in subject_lower: icon = "⚙️"
                        else: icon = "📚"

                        # Отрисовываем красивую HTML-карточку
                        st.markdown(f"""
                        <div class="lesson-card">
                            <div class="lesson-time">{time_slot}</div>
                            <div class="lesson-info">
                                <p class="lesson-subject">{icon} {subject}</p>
                                <p class="lesson-teacher">👤 {teacher}</p>
                            </div>
                            <div class="lesson-room">📍 {room}</div>
                        </div>
                        """, unsafe_allow_html=True)
        else:
            st.warning("Не удалось найти дни недели в файле.")

    except Exception as e:
        st.error(f"Ошибка при чтении файла. Убедитесь, что он соответствует шаблону. Детали: {e}")
else:
    st.info("👆 Пожалуйста, загрузите файл, чтобы увидеть расписание.")

