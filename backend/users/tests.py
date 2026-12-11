from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

User = get_user_model()


class SignupLoginTest(APITestCase):
    # 회원가입이 되면 로그인까지 되는지, 서비스의 가장 기본 흐름이라 먼저 확인

    def setUp(self):
        self.data = {
            "user_id": "woojin",
            "email": "woojin@example.com",
            "password": "Testpass!234",
            "nickname": "우진",
        }

    def test_signup_creates_user(self):
        res = self.client.post("/api/auth/signup/", self.data, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertTrue(User.objects.filter(user_id="woojin").exists())

    def test_signup_same_id_fails(self):
        # 같은 아이디로 두 번 가입하면 막혀야 함
        self.client.post("/api/auth/signup/", self.data, format="json")
        other = dict(self.data, email="other@example.com")
        res = self.client.post("/api/auth/signup/", other, format="json")
        self.assertEqual(res.status_code, 400)

    def test_login_returns_token(self):
        self.client.post("/api/auth/signup/", self.data, format="json")
        res = self.client.post(
            "/api/auth/login/",
            {"user_id": "woojin", "password": "Testpass!234"},
            format="json",
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn("access", res.data)

    def test_login_wrong_password_fails(self):
        self.client.post("/api/auth/signup/", self.data, format="json")
        res = self.client.post(
            "/api/auth/login/",
            {"user_id": "woojin", "password": "wrong"},
            format="json",
        )
        self.assertEqual(res.status_code, 401)
