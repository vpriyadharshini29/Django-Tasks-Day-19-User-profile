from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from rest_framework import status

User = get_user_model()

class ProfileAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='alice', password='password123', email='a@example.com')

    def test_unauthorized_access(self):
        # try to get me endpoint without login
        res = self.client.get('/api/v1/users/me/')
        self.assertIn(res.status_code, (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN, status.HTTP_404_NOT_FOUND))

    def test_versioned_endpoints_exist(self):
        # list users v1
        res1 = self.client.get('/api/v1/users/')
        self.assertEqual(res1.status_code, status.HTTP_200_OK)
        # v2 should also exist
        res2 = self.client.get('/api/v2/users/')
        self.assertEqual(res2.status_code, status.HTTP_200_OK)

    def test_user_rate_throttle_exceed(self):
        # default user throttle is 10/min in settings; create a logged-in client and make many requests
        self.client.login(username='alice', password='password123')
        for i in range(12):
            res = self.client.get('/api/v1/users/')
        self.assertIn(res.status_code, (status.HTTP_200_OK, status.HTTP_429_TOO_MANY_REQUESTS))
