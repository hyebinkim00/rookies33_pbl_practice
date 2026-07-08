import pandas as pd
import numpy as np

import matplotlib.pyplot as plt

# 한글 폰트 설정
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

class StudentScoreAnalysis :
    def __init__(self):
        # 학생 20명 
        self.students = [f'학생{i}' for i in range(1,21)]
        
        # 과목 수학 영어 과학 (50~100사이 난수)
        self.df = pd.DataFrame({
            "name": self.students,
            "math" : np.random.randint(50,101,20),
            "english" : np.random.randint(50,101,20),
            "science" : np.random.randint(50,101,20),
        })

    # 과목별 평균 점수 막대그래프
    def subjects_average(self):
        subject_avg = self.df[["math", "english", "science"]].mean()

        # 막대그래프
        plt.figure(figsize=(6, 4))
        plt.bar(subject_avg.index, subject_avg.values)

        for i, v in enumerate(subject_avg.values):
            plt.text(i, v, f"{v:.1f}", ha="center", va="bottom")

        plt.title("과목별 평균 점수")
        plt.xlabel("과목")
        plt.ylabel("평균 점수")

        plt.show()

    # 평균 성적 상위 5명 막대 그래프
    def high_rank(self):
        #  axis=1 행(: 학생) 기준으로 평균
        self.df["students_avg"] = self.df[["math", "english", "science"]].mean(axis=1)
        # 내림차순으로 정렬하여 5명 뽑기
        top5 = self.df.sort_values("students_avg", ascending=False).head(5)

        # 막대그래프
        plt.figure(figsize=(6, 4))
        plt.bar(top5['name'], top5['students_avg'])
        
        for i, v in enumerate(top5['students_avg']):
            plt.text(i, v, f"{v:.1f}", ha="center", va="bottom")

        plt.title("평균 성적 상위 5명")
        plt.xlabel("이름")
        plt.ylabel("평균 점수")

        plt.show()

st_test = StudentScoreAnalysis()

#평균 성적 상위 5명 막대 그래프 호출
st_test.subjects_average()
st_test.high_rank()#