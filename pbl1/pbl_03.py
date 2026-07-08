class StudentScores:
    
    # 생성자 : 파일을 읽고 데이터를 딕셔너리에 저장
    def __init__(self):

        self.students = {}

        try:
            #  scores_korean.txt 파일 읽어와서 데이터 저장
            with open('scores_korean.txt', "r", encoding="utf-8") as f:
                for line in f:
                    try:
                        name, score = line.strip().split(",")
                        self.students[name] = int(score)
                    except ValueError:
                        continue
        except FileNotFoundError:
            print('파일을 찾을수 없습니다.') 
        except Exception as e:
            print ('오류 발생 :',e)          


    # 평균 점수 계산 메서드
    def calculate_average(self):
        total = sum(self.students.values())
        try:
            return total / len(self.students)
        except: 
            return 0

    # 평균 이상 학생 리스트 반환 메서드
    def get_above_average(self):
        result = []
        avg = self.calculate_average()

        for name, score in self.students.items():
            if score >= avg :
                result.append(name)
                
        return result

    # 평균 이하 학생 데이터를 별도 파일로 저장하는 메서드
    def save_below_average(self):
        avg = self.calculate_average()

        with open('below_average_korean.txt','w', encoding="utf-8") as f :
            for name , score in self.students.items() :
                if avg >= score:
                    f.write(f'{name},{score}\n')

    # 평균 점수와 평균 이상 학생 리스트 출력
    def print_summary(self):
        avg = self.calculate_average()
        s_list = self.get_above_average()
        print(f"평균 점수: {avg:.2f}")
        print(f"평균 이상 학생 리스트: {s_list}")

        
# 객체 생성
st_test =  StudentScores()

#  메서드 실행
st_test.save_below_average()
st_test.print_summary()
