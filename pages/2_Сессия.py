import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database import (
    add_subject, get_all_subjects, add_question, 
    get_all_questions_by_subject, update_status, 
    get_random_question, delete_question, delete_subject,
    add_questions_from_list, update_answer
)

st.set_page_config(page_title="Сессия", page_icon="📚", layout="wide")

# стиль csss
st.markdown("""
<style>
        /*стили для зоны загрузки файла внутри выпад блока */
    [data-testid="stExpander"] section[data-testid="stFileUploaderDropzone"] {
        background-color: #E3F2FD !important; /* Светло-голубой */
        border: 1px dashed #90CAF9 !important;
        border-radius: 8px !important;
    }

    
    
    /*текст внутри загрузчика */
    [data-testid="stExpander"] section[data-testid="stFileUploaderDropzone"] * {
        color: #1F2937 !important; /* Темный текст */
    }


    /* стили для всех инпутов */
    div[data-baseweb="input"] {
        background-color: #E3F2FD !important;
        border-radius: 8px !important;
        border: 1px solid #90CAF9 !important;
    }

    /* фон */
    [data-testid="stForm"] div[data-baseweb="input"],
    [data-testid="stForm"] div[data-baseweb="base-input"],
    [data-testid="stForm"] input {
        background-color: #E3F2FD !important;
        background: #E3F2FD !important; /* Дублируем для надежности */
        color: #1F2937 !important;
        border-radius: 8px !important;
        border: 1px solid #90CAF9 !important;
    }

    /*удалить темный фон внутри формы */
    [data-testid="stForm"] div[data-baseweb="input"] > div {
        background-color: transparent !important;
    }
    
    /* удалить фон у самой формы */
    [data-testid="stForm"] {
        background-color: transparent !important;
        border: none !important;
        padding: 0 !important;
    }
    
    /*стили для карточек */
    .question-card { background-color: white; border-radius: 12px; padding: 15px 20px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); border-left: 4px solid #1F2937; }
    .question-card.known { border-left: 4px solid #4CAF50; opacity: 0.8; }
    .question-text { font-size: 16px; font-weight: 500; color: #333; margin: 0; }
    .question-answer { font-size: 14px; color: #666; margin-top: 5px; font-style: italic; }
    h1, h2, h3 { color: #1F2937; }

        
    .flashcard {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 20px;
        padding: 40px 20px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        text-align: center;
        border: 2px solid #E3F2FD;
        min-height: 250px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        margin-bottom: 20px;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .flashcard:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.15);
    }
    
    .flashcard-question {
        font-size: 28px;
        font-weight: 700;
        color: #1F2937;
        margin: 0;
    }
    
    .flashcard-answer {
        font-size: 22px;
        font-weight: 500;
        color: #E59866; /* Персиковый цвет */
        margin-top: 20px;
        padding-top: 20px;
        border-top: 2px dashed #E3F2FD;
    }
    
    .flashcard-label {
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #999;
        margin-bottom: 15px;
        font-weight: 600;
    }



</style>
""", unsafe_allow_html=True)

st.title("📚 Моя подготовка к сессии")

#память дя папки
if 'current_subject' not in st.session_state:
    st.session_state.current_subject = None

# главное меню
if st.session_state.current_subject is None:
    st.subheader("📂 Выберите предмет")
    
    # создания предмета
    with st.form("add_subject_form", clear_on_submit=True):
        new_subject = st.text_input("Название нового предмета")
        submit_subject = st.form_submit_button("Создать предмет")
        
        if submit_subject:
            clean_name = new_subject.strip()
            if not clean_name:
                st.error("Название предмета не может быть пустым!")
            else:
                subjects = get_all_subjects()
                existing_names = [s[1].lower() for s in subjects if s[1]]
                
                if clean_name.lower() in existing_names:
                    st.warning("Такой предмет уже есть в списке!")
                else:
                    add_subject(clean_name)
                    st.rerun()

    subjects = get_all_subjects()
    
    if subjects:
        st.write("Нажмите на кнопку, чтобы зайти в папку:")
        
        for i, s in enumerate(subjects):
            subject_id = s[0]
            subject_name = s[1]
            
            if subject_name and str(subject_name).strip():
                #колонки для папки и кнопки удаления
                col_open, col_del = st.columns([4, 1])
                
                with col_open:
                    if st.button(f"📁 {subject_name}", key=f"folder_{i}_{subject_id}", use_container_width=True):
                        st.session_state.current_subject = (subject_id, subject_name)
                        st.rerun()
                        
                with col_del:
                    if st.button("🗑️", key=f"del_subj_{subject_id}"):
                        delete_subject(subject_id)
                        st.rerun()
    else:
        st.info("У вас пока нет предметов. Создайте первый!")

# не в папке
else:
    subj_id, subj_name = st.session_state.current_subject
    
    #кнопка назад
    if st.button("⬅️ Назад к предметам"):
        st.session_state.current_subject = None
        st.rerun()
        
    st.subheader(f"📁 Предмет: {subj_name}")

    # верхний прогресс
    folder_questions = get_all_questions_by_subject(subj_id)
    total = len(folder_questions)
    known = sum(1 for q in folder_questions if q[3] == 'Знаю')
    
    if total > 0:
        progress = known / total
        st.write(f"**Освоено:** {known} из {total}")
        st.progress(progress)
    else:
        st.info("В этой папке пока нет вопросов.")

    st.divider()

    # форма добавить вопрос
    st.markdown("### ✍️ Добавить новый вопрос")
    with st.form("add_question_form", clear_on_submit=True):
        new_question = st.text_input('Создайте новый вопрос')
        new_answer = st.text_input('Напишите краткий ответ (для карточек)')
        submit_q = st.form_submit_button("Добавить вопрос")

    if submit_q:
        clean_q = new_question.strip()
        clean_a = new_answer.strip()
        if clean_q:
            add_question(subj_id, clean_q, clean_a)
            st.rerun()
        else:
            st.warning("Вопрос не может быть пустым!")

    #згрузка из файла
    with st.expander("📥 Или загрузить вопросы из файла"):
        uploaded_file = st.file_uploader("Выберите .txt файл (каждая строка - новый вопрос)", type=["txt"])
        if uploaded_file is not None:
            string_data = uploaded_file.getvalue().decode("utf-8")
            questions_list = [line for line in string_data.split('\n') if line.strip()]
            if st.button(f"Добавить {len(questions_list)} вопросов"):
                add_questions_from_list(subj_id, questions_list)
                st.success("Вопросы добавлены!")
                st.rerun()

    st.divider()

        #вкладки список и карточки
    tab1, tab2 = st.tabs(["📝 Список вопросов", "🎴 Карточки"])

    # список
    with tab1:
        if not folder_questions:
            st.info("В этой папке пока нет вопросов.")
        else:
            for index, item in enumerate(folder_questions):
                q_id = item[0]
                q_text = item[2]
                q_status = item[3]
                q_answer = item[4] if len(item) > 4 and item[4] else ""
                
                # определение класса для CSS выучен или нет
                card_class = "question-card known" if q_status == 'Знаю' else "question-card"
                text_style = "text-decoration: line-through; color: #888;" if q_status == 'Знаю' else ""
                
                #вывод карточку вопроса
                st.markdown(f"""
                <div class="{card_class}">
                    <p class="question-text" style="{text_style}">{index+1}. {q_text}</p>
                    {f'<p class="question-answer">Ответ: {q_answer}</p>' if q_answer else ''}
                </div>
                """, unsafe_allow_html=True)
                
                #кнопки управления под карточкой
                                
                col_status, col_del = st.columns([3, 1])
                
                with col_status:
                    if q_status != 'Знаю':
                        if st.button('✅ Выучил', key=f'btn_{q_id}'):
                            update_status(q_id, 'Знаю')
                            st.rerun()
                    else:
                        if st.button('🔄 Вернуть', key=f'undo_{q_id}'):
                            update_status(q_id, "Не знаю")
                            st.rerun()
                            
                with col_del:
                    if st.button('🗑️', key=f'del_q_{q_id}'):
                        delete_question(q_id)
                        st.rerun()

                # добавление ответа под вопрос после загрузки
                if not q_answer:
                    with st.form(key=f"form_ans_{q_id}"):
                        new_ans = st.text_input("Напишите краткий ответ:", key=f"ans_in_{q_id}")
                        if st.form_submit_button("Сохранить ответ"):
                            update_answer(q_id, new_ans)
                            st.rerun()
                
                st.write("") #отступ между вопросами

        # карточки
    with tab2:
        if 'card_state' not in st.session_state:
            st.session_state.card_state = "question"
        if 'current_card' not in st.session_state or st.session_state.get('card_subj_id') != subj_id:
            st.session_state.current_card = get_random_question(subj_id)
            st.session_state.card_subj_id = subj_id
            st.session_state.card_state = "question"

        random_q = st.session_state.current_card

        if not random_q:
            st.info("Нет вопросов для карточек.")
        else:
            q_id = random_q[0]
            q_text = random_q[2]
            q_answer = random_q[4] if len(random_q) > 4 and random_q[4] else "Ответ не записан"

            if st.session_state.card_state == "question":
                st.markdown(f"""
                <div class="flashcard">
                    <p class="flashcard-label">Вопрос</p>
                    <p class="flashcard-question">{q_text}</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("🔄 Перевернуть карточку", use_container_width=True):
                    st.session_state.card_state = "answer"
                    st.rerun()
            else:
                st.markdown(f"""
                <div class="flashcard">
                    <p class="flashcard-label">Ответ</p>
                    <p class="flashcard-answer">{q_answer}</p>
                </div>
                """, unsafe_allow_html=True)
                col_yes, col_no = st.columns(2)
                with col_yes:
                    if st.button("✅ Знаю", use_container_width=True):
                        update_status(q_id, 'Знаю')
                        st.session_state.current_card = get_random_question(subj_id)
                        st.session_state.card_state = "question"
                        st.rerun()
                with col_no:
                    if st.button("❌ Не знаю", use_container_width=True):
                        update_status(q_id, 'Не знаю')
                        st.session_state.current_card = get_random_question(subj_id)
                        st.session_state.card_state = "question"
                        st.rerun()
