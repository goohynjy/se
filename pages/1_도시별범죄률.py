import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 한글 깨짐 방지 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

st.title("📌 도시별 범죄율 현황 조회")
st.markdown("---")

try:
    df = pd.read_csv("조경면적과 시설이 범죄율이 미치는 상관관계 분석.csv")
    
    # 지역 선택 셀렉트박스
    regions = sorted(df['지역'].unique())
    selected_region = st.selectbox("범죄율 현황을 확인할 도시를 선택하세요:", regions)
    
    # 해당 지역 데이터 필터링
    region_df = df[df['지역'] == selected_region].sort_values('연도')
    
    st.subheader(f"📊 {selected_region} 도시 데이터 지표")
    st.dataframe(region_df, use_container_width=True)
    
    # 시각화 그래프 영역
    st.markdown("### 📈 범죄 현황 시각화")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**인구 10만명당 범죄율 지표**")
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        sns.barplot(data=region_df, x='연도', y='인구_10만명당_범죄율', color='orangered', ax=ax1)
        ax1.set_xlabel("연도")
        ax1.set_ylabel("범죄율 (10만명당 건수)")
        st.pyplot(fig1)
        
    with col2:
        st.write("**절대 범죄발생총건수 변화**")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.lineplot(data=region_df, x='연도', y='범죄발생총건수', marker='o', color='navy', ax=ax2)
        ax2.set_xlabel("연도")
        ax2.set_ylabel("총 발생 건수 (건)")
        st.pyplot(fig2)

except Exception as e:
    st.error(f"데이터 조회 도중 오류 발생: {e}")
