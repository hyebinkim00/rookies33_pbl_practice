import os
import time
import re

# 1. 새로운 파일 탐지 대상 디렉터리
MONITOR_DIR = "./monitor_directory"

# 2. 주의 파일 확장자
DANGER_EXTENSIONS = (".py", ".js", ".class")

# 3. 주요 정보 탐지 주석, 이메일, SQL문
EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
PY_COMMENT_PATTERN = r"#.*"
JS_COMMENT_PATTERN = r"//.*"
MULTI_COMMENT_PATTERN = r"/\*[\s\S]*?\*/"
SQL_PATTERN = r"\b(SELECT|INSERT|UPDATE|DELETE|CREATE|DROP|ALTER|FROM|WHERE)\b"


def analyze_file(filepath):

    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception as e:
        print(f"파일 읽기에 실패 하였습니다: {e}")
        return

    # 주석 탐지
    py_comments = re.findall(PY_COMMENT_PATTERN, content)
    js_comments = re.findall(JS_COMMENT_PATTERN, content)
    multi_comments = re.findall(MULTI_COMMENT_PATTERN, content)

    # 이메일 탐지
    emails = re.findall(EMAIL_PATTERN, content)
    
    # SQL 탐지
    sqls = re.findall(SQL_PATTERN, content, re.IGNORECASE)

    # 결과 출력
    if emails:
        print("\n[이메일 탐지]")
        for email in emails:
            print(email)

    if py_comments or js_comments or multi_comments:
        print("\n[주석 탐지]")

        for comment in py_comments:
            print(comment)

        for comment in js_comments:
            print(comment)

        for comment in multi_comments:
            print(comment)

    if sqls:
        print("\n[SQL 키워드 탐지]")
        print(set(sqls))


def monitor_directory():
   
    if not os.path.exists(MONITOR_DIR):
        os.makedirs(MONITOR_DIR)

    print("디렉터리 모니터링 시작...")
    print(MONITOR_DIR)

    before = set(os.listdir(MONITOR_DIR))

    while True:

        time.sleep(1)

        after = set(os.listdir(MONITOR_DIR))

        new_files = after - before

        for file in new_files:

            print("="*30)
            print(f"새로운 파일 탐지 : {file}")

            # 주의 파일 여부 확인
            if file.endswith(DANGER_EXTENSIONS):
                print("[경고] 주의 대상 파일 입니다.")

            filepath = os.path.join(MONITOR_DIR, file)

            if os.path.isfile(filepath):
                analyze_file(filepath)

            print("="*30)

        before = after


if __name__ == "__main__":
    monitor_directory()