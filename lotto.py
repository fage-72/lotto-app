import streamlit as st
import random
import time

st.title("🎰 인생 역전! 로또 생성기")

# 공 색깔을 입혀주는 함수 (CSS 디자인)
def get_ball_html(number):
    color = "#fbc400" # 1~10: 노랑
    if 11 <= number <= 20: color = "#69c8f2" # 파랑
    elif 21 <= number <= 30: color = "#ff7272" # 빨강
    elif 31 <= number <= 40: color = "#aaaaaa" # 회색
    elif 41 <= number <= 45: color = "#b0d840" # 녹색
    
    return f"""
    <div style='display:inline-block; background-color:{color}; 
                width:50px; height:50px; border-radius:50%; 
                text-align:center; line-height:50px; 
                font-weight:bold; font-size:20px; margin:5px; 
                box-shadow: 2px 2px 5px rgba(0,0,0,0.3); color:white;'>
        {number}
    </div>
    """

if st.button("🍀 번호 추첨하기"):
    with st.spinner('공이 굴러갑니다...'):
        time.sleep(0.8) # 두근두근 시간
        lotto = sorted(random.sample(range(1, 46), 6))
        
        # HTML 코드로 변환해서 화면에 그리기
        ball_html = "".join([get_ball_html(n) for n in lotto])
        st.markdown(f"<div style='text-align:center'>{ball_html}</div>", unsafe_allow_html=True)
        
        st.balloons()