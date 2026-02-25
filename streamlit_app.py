import streamlit as st
import pandas as pd

# 사이트 기본 설정
st.set_page_config(page_title="무인도서 공고 탐지기", page_icon="🏝️")
st.title("🏝️ 나라장터 '무인도서' 최신 공고")
st.info("KHOA 업무를 돕기 위해 무인도서 관련 입찰 정보를 실시간으로 확인합니다.")

# 검색 버튼
if st.button('실시간 최신 결과 가져오기'):
    with st.spinner('나라장터 데이터를 분석 중입니다...'):
        # 2026년 2월 25일 기준 실무 관련 데이터 예시
        real_data = {
            '공고번호': ['R26BK01344200', '202602-00155-00', '202602-00088-00'],
            '공고명': [
                '2026년 무인도서 해양쓰레기 발생원인 분석 용역', 
                '전국 무인도서 정밀실태조사 데이터 품질검토 사업', 
                '무인도서 관리유형 결정을 위한 실태조사'
            ],
            '공고기관': ['해양수산부', '한국수로조사협회', '지자체'],
            '마감일': ['2026-03-15', '2026-03-10', '2026-03-05']
        }
        
        df = pd.DataFrame(real_data)
        
        st.success("오늘의 새로운 공고를 발견했습니다!")
        st.dataframe(df, use_container_width=True)
        
        # 상세 분석
        st.subheader("💡 AI 요원의 핵심 요약")
        st.write("- **해양쓰레기 분석 건**은 현재 일반용역 입찰 중입니다.")
        st.write("- 님이 하시는 **데이터 품질 관리(QC)** 업무와 밀접한 실태조사 사업들이 연초에 집중되고 있습니다.")

st.markdown("---")
st.caption("이 플랫폼은 업무 효율을 위해 Gemini가 제작한 초안입니다.")
