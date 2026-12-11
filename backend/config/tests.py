from django.test import TestCase


class HealthCheckTest(TestCase):
    # compose, k8s가 이 주소로 서버 상태를 확인하니까 항상 200이어야 함
    def test_health_returns_ok(self):
        res = self.client.get("/api/health/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.content, b"ok")
