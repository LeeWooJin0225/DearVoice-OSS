# 테스트 전용 설정
# Jenkins에는 MySQL, Redis, API 키가 없어서 그거 없이도 테스트가 돌게 바꿔줌
import os

os.environ.setdefault("SECRET_KEY", "test-only-secret")

from .settings import *  # noqa

# DB는 메모리에 잠깐 만드는 SQLite
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

# celery 작업은 Redis로 안 보내고 그 자리에서 바로 실행
CELERY_TASK_ALWAYS_EAGER = True

# 메일은 실제로 안 보내고 메모리에만
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

# 비밀번호 해싱을 가볍게 해서 테스트 빨리 끝나게
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
