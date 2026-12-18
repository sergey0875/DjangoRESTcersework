from datetime import time, timedelta
from unittest import TestCase
from unittest.mock import patch

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from habits.models import Habit
from habits.services import send_telegram_message
from users.models import CustomUser


class HabitTestCase(APITestCase):
    def setUp(self)-> None:
        self.user =CustomUser.objects.create(email="sepaaa50@gmail.com")
        self.other_user=CustomUser.objects.create(email="antonio@mail.ru")

        self.habit = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(12, 0),
            action="Выпить стакан воды",
            is_pleasant=False,
            periodicity=1,
            duration=60,
            is_public=True,
        )
        self.client.force_authenticate(user=self.user)

        self.other_habit = Habit.objects.create(
            user=self.other_user,
            place="Парк",
            time=time(18, 0),
            action="Пробежка",
            is_pleasant=False,
            periodicity=1,
            duration=100,
            is_public=True,
        )
        self.client.force_authenticate(user=self.user)

    def test_create_habit(self):
        """Тестирование создания привычки (perform_create)"""
        url = reverse("habits:habits-list")
        data = {
            "time": "14:01:02",
            "action": "Читать книгу",
            "duration": 60,
            "place": "Диван",
            "is_pleasant": False,
            "periodicity": 1,
            "is_public": False,
        }
        response = self.client.post(url, data=data, format="json")

        self.assertEqual(response.status_code,status.HTTP_201_CREATED)


    def test_list_habits(self):
        """Тестирование получения списка только своих привычек (get_queryset)"""
        url = reverse("habits:habits-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_retrieve_habit(self):
        """Тестирование просмотра одной своей привычки"""
        url = reverse("habits:habits-detail", args=(self.habit.pk,))
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_create_habits(self):
        """Тестирование создания привычки"""

        data={
            'user': 'test',
            'time':'14:01:02',
            'action':'test',
            'duration': '5',
            'place':'test',
            'is_pleasant':'True'


        }

        response= self.client.post(
            '/habits/habits/',
            data=data, format='json'

        )

        self.assertEqual(response.status_code,status.HTTP_201_CREATED)




    def test_update_habits(self):
        """Тестирование редактирования привычки"""

        url = reverse('habits:habits-detail', args=(self.habit.pk,))

        data={
                'user': 'sergo',
                'time':'14:11:02',
                'action':'acti',
                'duration': '5',
                'place':'test',
                'is_pleasant':'False'


            }


        response= self.client.patch(
                url,
                data=data, format='json'

            )

        self.assertEqual(response.status_code,status.HTTP_200_OK)


    def test_delete_habits(self):
        """Тестирование удаления привычки"""

        url=reverse('habits:habits-detail', args=(self.habit.pk,))
        data = {
            'user': 'sergo',
            'time': '14:11:02',
            'action': 'acti',
            'duration': '5',
            'place': 'test',
            'is_pleasant': 'False'

        }

        response=self.client.delete(url,data=data,format='json')

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


    def test_public_habits(self):
        """Тестирование публичного просмотра"""
        response=self.client.get('/habits/public/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_unauthenticated_access(self):
        """Тестирование запрета доступа для неавторизованного пользователя"""
        self.client.force_authenticate(user=None)
        url = reverse("habits:habits-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)



class TelegramServiceTestCase(TestCase):
    @patch("habits.services.requests.post")
    def test_send_telegram_message(self, mock_post):
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {"ok": True}

        send_telegram_message(chat_id="123456789", text="Пора выпить воды")

        mock_post.assert_called_once()
        _, kwargs = mock_post.call_args
        self.assertEqual(kwargs["data"]["chat_id"], "123456789")
        self.assertIn("Пора выпить воды", kwargs["data"]["text"])


