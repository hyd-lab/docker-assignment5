# 1. 파이썬 3.9 슬림 버전 이미지를 기반으로 시작합니다.
FROM python:3.9-slim

# 2. 컨테이너 내부에서 코드가 실행될 작업 디렉토리를 /app으로 설정합니다.
WORKDIR /app

# 3. 라이브러리 설치를 위해 requirements.txt를 먼저 복사합니다.
COPY requirements.txt .

# 4. 복사한 requirements.txt에 적힌 패키지들을 설치합니다.
RUN pip install --no-cache-dir -r requirements.txt

# 5. 현재 폴더의 모든 파일(main.py, courses.json 등)을 컨테이너 내부로 복사합니다.
COPY . .

# 6. 컨테이너가 켜질 때 uvicorn으로 FastAPI 앱을 실행합니다. (포트는 8000번)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]