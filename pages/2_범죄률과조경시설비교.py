import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

st.title("🎯 범죄율과 조경시설 및 방범시설 상관관계 비교")
st.markdown("---")

try:
    df = pd.read_csv("조경면적과 시설이 범죄율이 미치는 상관관계 분석.csv")
    
    # 분석의 타당성을 위해 가장 최근 연도 데이터로 고정
    latest_year = df['연도'].max()
    df_latest = df[df['연도'] == latest_year].copy()
    
    st.caption(f"ℹ️ 이 분석은 변수 간 간섭을 줄이기 위해 최신 공통 시점인 **{latest_year}년** 데이터를 기준으로 정밀 분석합니다.")
    
    # 1. 멀티셀렉트로 비교할 특정 지자체들만 필터링 기능 추가
    all_regions = list(df_latest['지역'].unique())
    selected_regions = st.multiselect(
        "비교 분석 공간에 포함할 도시들을 선택하세요 (전체 선택 권장):", 
        all_regions, 
        default=all_regions
    )
    
    if not selected_regions:
        st.warning("⚠️ 분석을 진행할 도시를 최소 한 개 이상 선택해 주세요.")
    else:
        compare_df = df_latest[df_latest['지역'].isin(selected_regions)]
        
        st.subheader("📈 환경설계(CPTED) 요인별 회귀분석 및 가설 대조")
        st.info("💡 **가설 진단법**: 추세선이 **우하향(📉)**하는 경향을 보인다면, 해당 인프라가 많을수록 범죄율이 억제된다는 가설이 성립합니다.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**1) 방범 CCTV 설치 수와 범죄율 간 관계**")
            fig1, ax1 = plt.subplots(figsize=(6, 5))
            # regplot을 통해 추세선(회귀선) 표현
            sns.regplot(data=compare_df, x='CCTV_설치수', y='인구_10만명당_범죄율', ax=ax1, color='royalblue', scatter_kws={'s':130})
            
            # 각 데이터 점 옆에 도시 이름 매핑
            for i in range(len(compare_df)):
                ax1.annotate(compare_df['지역'].iloc[i], 
                             (compare_df['CCTV_설치수'].iloc[i], compare_df['인구_10만명당_범죄율'].iloc[i]),
                             xytext=(4, 4), textcoords='offset points', fontsize=9)
            ax1.set_xlabel("CCTV 설치수 (개)")
            ax1.set_ylabel("인구 10만명당 범죄율")
            st.pyplot(fig1)
            
        with col2:
            st.write("**2) 도시 조경 면적(㎡)과 범죄율 간 관계**")
            fig2, ax2 = plt.subplots(figsize=(6, 5))
            sns.regplot(data=compare_df, x='조경면적_m2', y='인구_10만명당_범죄율', ax=ax2, color='forestgreen', scatter_kws={'s':130})
            
            for i in range(len(compare_df)):
                ax2.annotate(compare_df['지역'].iloc[i], 
                             (compare_df['조경면적_m2'].iloc[i], compare_df['인구_10만명당_범죄율'].iloc[i]),
                             xytext=(4, 4), textcoords='offset points', fontsize=9)
            ax2.set_xlabel("조경면적 (㎡)")
            ax2.set_ylabel("인구 10만명당 범죄율")
            st.pyplot(fig2)
            
        # 📝 데이터 해석 및 보고서 피드백
        st.markdown("---")
        st.subheader("📝 통계 데이터를 통한 가설 검증 결론")
        st.markdown("""
        * **인프라 쏠림 현상 관측**: 데이터를 확인하면 서울과 경기 지역은 CCTV와 조경면적이 압도적으로 크지만, 인구 밀집도와 유동 인구 요인으로 인해 10만 명당 범죄율도 함께 높게 형성되는 특이 패턴(우상향 혹은 보합)이 발생할 수 있습니다.
        * **생기부 확장 제안**: 이를 통해 **"단순한 인프라 투자의 양적 팽창보다, 유동인구 및 범죄 다발 구역(Hotspot)에 가중치를 두어 촘촘하게 배치하는 '수요 맞춤형 CPTED 정밀 환경설계'가 필요하다"**고 보고서의 최종 정책 제안을 다듬으면 행정학·도시공학적 관점에서 훨씬 깊이 있는 결과물이 완성됩니다.
        """)

except Exception as e:
    st.error(f"오류가 발생했습니다: {e}")
