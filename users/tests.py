from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class UserTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="admin@mail.ru", is_staff=True)
        self.client.force_authenticate(user=self.user)

    def test_user_create(self):
        """Тестирование создания пользователя."""
        data = {"email": "stanislav@list.ru", "password": "111111"}

        url = reverse("users:user_registration")
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.assertEqual(User.objects.all().count(), 2)

    def test_user_token(self):
        """Тестирование получения токена для пользователя."""
        self.user.set_password("123")
        self.user.save()
        data = {"email": self.user.email, "password": "123"}

        token_url = reverse("users:token_obtain_pair")
        response = self.client.post(token_url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_user_token_refresh(self):
        """Тестирование обновления токена для пользователя."""
        self.user.set_password("123")
        self.user.save()
        data = {"email": self.user.email, "password": "123"}

        token_url = reverse("users:token_obtain_pair")
        token_response = self.client.post(token_url, data)
        refresh_token = token_response.json()["refresh"]

        refresh_data = {"refresh": refresh_token}

        refresh_token_url = reverse("users:token_refresh")
        response = self.client.post(refresh_token_url, refresh_data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_user_delete(self):
        """Тестирование удаления пользователя."""
        url = reverse("users:user_delete", args=(self.user.pk,))
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        self.assertEqual(User.objects.all().count(), 0)
