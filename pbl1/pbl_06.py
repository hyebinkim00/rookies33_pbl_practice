import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 한글 폰트 설정
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

class CustomerSalesAnalysis :

    def __init__(self):
        # 1. 데이터 항목 : 고객명, 구매일자, 상품명, 수량, 단가
        self.df = pd.DataFrame({
            "customer_name": np.random.choice(["yk", "dw", "wp", "sj", "hb"], 365),
            "purchase_date": pd.date_range("2026-01-01", "2026-12-31"),
            "product_name": np.random.choice(["마이크", "스피커", "키보드","책"], 365),
            "quantity": np.random.randint(1, 5, 365),
            "unit_price": np.random.randint(10000, 100000, 365)
        })

        # 매출 계산
        self.df["sales"] = self.df["quantity"] * self.df["unit_price"]

    #  2. 월별 매출 총합 막대 그래프
    def monthly_sales(self):
        self.df["month"] = self.df["purchase_date"].dt.to_period("M")
        monthly = self.df.groupby("month")["sales"].sum()

        plt.figure(figsize=(8,4))
        plt.bar(monthly.index.astype(str), monthly.values)

        plt.title("월별 매출")
        plt.xticks(rotation=45)
        plt.show()

    # 3. 고객별 누적 매출 파이 차트
    def customer_sales(self):
        customer = self.df.groupby("customer_name")["sales"].sum()

        plt.figure(figsize=(6,6))
        plt.pie(customer.values, labels=customer.index, autopct="%1.1f%%")

        plt.title("고객별 매출 비율")
        plt.show()


# 객체 생성 및 데이터 구성
customersales_test = CustomerSalesAnalysis()
#월별 매출 총합 막대 그래프 시각화
customersales_test.monthly_sales()
#고객별 누적 매출 파이 차트 시각화
customersales_test.customer_sales()