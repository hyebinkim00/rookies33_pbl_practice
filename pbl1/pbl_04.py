# 월별 매출 추이
# pandas , NumPy ,Matplotlib

# 2024년 1~12월 까지 날짜생성
# 일별 매출 (1000 ~ 100000)을 난수로 생성하여 저장
# 월별 매출 총합 계산 후 시각화

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


class SalesAnalysis :

    # 2024년 1~12월 까지 날짜생성
    # 일별 매출 (1000 ~ 100000)을 난수로 생성하여 저장
    def __init__(self):
        self.dates = pd.date_range(start="2024-01-01",end="2024-12-31")
        self.sales = np.random.randint(1000,10001,size=len(self.dates))

        self.df = pd.DataFrame({
            "date": self.dates,
            "sales" : self.sales
        })
    
    # 월별 집계
    def analysis(self):
         
        # 월단위 컬럼 생성
        self.df["month"] = self.df["date"].dt.to_period("M")
        self.monthly_sales = self.df.groupby("month")["sales"].sum()

        # 월별 매출 시각화 호출
        self.plt_chart()

    # 시각화 및 한국 폰트 설정
    def plt_chart(self):

        # 한글 폰트 설정
        plt.rcParams["font.family"] = "Malgun Gothic"
        plt.rcParams["axes.unicode_minus"] = False

        plt.figure(figsize=(10,5))

        plt.plot(self.monthly_sales.index.astype(str), self.monthly_sales.values, marker="o")
        plt.title("2024 월별 매출")
        plt.xlabel("월")
        plt.ylabel("매출")

        plt.xticks(rotation=45)

        plt.grid(True)
        plt.show()

# 객체 생성
salse_test = SalesAnalysis()
# 데이터 분석 시작
salse_test.analysis()