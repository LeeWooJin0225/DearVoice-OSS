FROM python:3.11-slim

# 로그가 바로바로 찍히게
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# mysqlclient 설치하려면 빌드 도구가 필요하고, 음성 변환에 ffmpeg 씀
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential default-libmysqlclient-dev pkg-config ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# requirements 먼저 복사해야 코드만 바꿨을 때 pip install을 다시 안 함
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

# runserver는 개발용이라 gunicorn으로 실행
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--timeout", "120"]
