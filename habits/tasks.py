from celery import shared_task
from django.utils import timezone

from habits.models import Habit
from habits.services import send_telegram_message


@shared_task
def send_habit_reminders():
    now = timezone.localtime().time().replace(second=0, microsecond=0)
    habits = Habit.objects.select_related("user").filter(
    time__hour=now.hour,
    time__minute=now.minute,
    user__telegram_chat_id__isnull=False,
    )
    for habit in habits:
        message = f"Напоминание: {habit.action} в {habit.place}"
        send_telegram_message(habit.user.telegram_chat_id, message)