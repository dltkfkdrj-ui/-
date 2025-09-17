import streamlit as st
import time
import threading

# 변수 초기화
잔여시간 = 0
cnt = 0
running = False

# 타이머 함수
def update_timer():
    global 잔여시간, running, cnt

    while 잔여시간 > 0 and running:
        time.sleep(1)
        잔여시간 -= 1
        st.session_state.time_left = 잔여시간
        st.session_state.click_count = cnt
        st.experimental_rerun()

    if 잔여시간 == 0:
        running = False
        st.session_state.time_left = 0
        st.session_state.final_count = cnt
        st.experimental_rerun()

# 타이머 시작 함수
def start_timer():
    global 잔여시간, cnt, running

    if running:  # 이미 타이머가 동작 중이면 중지
        return

    잔여시간 = 5
    cnt = 0
    running = True
    st.session_state.time_left = 잔여시간
    st.session_state.click_count = cnt
    st.session_state.final_count = None
    threading.Thread(target=update_timer, daemon=True).start()

# 클릭 함수
def click():
    global cnt
    if running:
        cnt += 1
        st.session_state.click_count = cnt

# 리셋 함수
def reset():
    global cnt
    cnt = 0
    st.session_state.click_count = cnt
    st.session_state.final_count = None
    st.session_state.time_left = 0

# Streamlit UI 구성
st.title("주어진 시간동안 최대한 많이 클릭하세요!")

# 타이머 레이블
if 'time_left' not in st.session_state:
    st.session_state.time_left = 0
if 'click_count' not in st.session_state:
    st.session_state.click_count = 0
if 'final_count' not in st.session_state:
    st.session_state.final_count = None

# 타이머와 클릭 횟수 표시
st.subheader(f"Time left: {st.session_state.time_left} seconds")
st.subheader(f"현재 횟수: {st.session_state.click_count}")

# 버튼: 타이머 시작
if st.session_state.time_left == 0 and st.session_state.final_count is None:
    if st.button("Start Timer"):
        start_timer()

# 버튼: 클릭
if st.session_state.time_left > 0 and st.session_state.final_count is None:
    if st.button("Click Me!"):
        click()

# 버튼: 리셋
if st.session_state.final_count is not None:
    st.subheader(f"최종 횟수: {st.session_state.final_count}")
    if st.button("Reset"):
        reset()
