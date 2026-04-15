import streamlit as st

st.set_page_config(page_title="RFL Assistant", page_icon="📘")

if "score" not in st.session_state:
    st.session_state.score = 0
if "checked" not in st.session_state:
    st.session_state.checked = False

st.title("Персонализированный помощник по РКИ")
st.subheader("Профиль ученика")
st.write("Страна: Китай")
st.write("Уровень: А2")
st.write("Трудная тема: глаголы движения")

with st.expander("Краткое объяснение"):
    st.markdown("""
**идти** — движение пешком в одном направлении сейчас  
**ходить** — движение пешком регулярно или не в одном направлении  
**ехать** — движение на транспорте в одном направлении сейчас  
**ездить** — движение на транспорте регулярно или не в одном направлении
""")

st.subheader("Мини-диагностика")

q1 = st.radio(
    "1. Я каждый день ___ в университет пешком.",
    ["иду", "хожу"],
    index=None
)

q2 = st.radio(
    "2. Сейчас я ___ домой на автобусе.",
    ["еду", "езжу"],
    index=None
)

q3 = st.radio(
    "3. Вчера мы ___ в центр на метро.",
    ["ехали", "ездили"],
    index=None
)

q4 = st.radio(
    "4. Обычно она ___ в библиотеку по субботам.",
    ["идёт", "ходит"],
    index=None
)

if st.button("Проверить"):
    st.session_state.score = 0
    feedback = []

    if q1 == "хожу":
        st.session_state.score += 1
    else:
        feedback.append("1: Для регулярного действия нужна форма «хожу».")

    if q2 == "еду":
        st.session_state.score += 1
    else:
        feedback.append("2: Для движения сейчас в одном направлении нужна форма «еду».")

    if q3 == "ехали":
        st.session_state.score += 1
    else:
        feedback.append("3: В контексте конкретной поездки подходит «ехали».")

    if q4 == "ходит":
        st.session_state.score += 1
    else:
        feedback.append("4: Для повторяющегося действия нужна форма «ходит».")

    st.session_state.checked = True
    st.success(f"Результат: {st.session_state.score} из 4")

    if feedback:
        st.warning("Персональный комментарий:")
        for item in feedback:
            st.write("- " + item)

    if st.session_state.score <= 2:
        st.info("Трудность связана с различением однократного и повторяющегося действия.")
    elif st.session_state.score == 3:
        st.info("Тема усваивается, но нужно закрепить контраст «сейчас / обычно».")
    else:
        st.info("Тема усвоена уверенно.")

st.subheader("Мини-диалог")
answer = st.text_input("Дополните фразу: «Сейчас я ___ в университет»")

if st.button("Проверить диалог"):
    if answer.strip().lower() == "иду":
        st.success("Верно.")
    else:
        st.error("Ожидаемая форма: «иду».")