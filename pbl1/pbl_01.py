import os
import re
import csv
from collections import Counter

# 1. 로그 파일 경로 입력
log_path = input("로그 파일 경로를 입력하세요: ")

# 2. 파일 존재 확인
if not os.path.exists(log_path):
    print("파일이 존재하지 않습니다.")
    exit()

# 3. IP 주소 패턴
ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

# 4. 빈도 계산 
counter = Counter()

with open(log_path, 'r', encoding='utf-8') as f:
    for line in f:
        ips = re.findall(ip_pattern, line)

        for ip in ips:
            counter[ip] += 1

# 5. 상위 3개 IP 출력
print("\n상위 3개 IP 주소")

for ip, count in counter.most_common(3):
    print(f"{ip}: {count}회")

# 6. CSV 저장
with open('ip_analysis.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)

    writer.writerow(['IP Address', 'Count'])

    for ip, count in counter.items():
        writer.writerow([ip, count])

print("\n분석 결과가 ip_analysis.csv에 저장되었습니다.")